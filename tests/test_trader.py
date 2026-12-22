import datetime
import types

import numpy as np
import pandas as pd
import pytest

import dynamic_trader_v2 as trader
from bl_trading.rnd import bs_call


@pytest.fixture
def bot(tmp_path):
    return trader.DynamicTrader(str(tmp_path / "log.csv"))


def signal(monkeypatch, *result):
    monkeypatch.setattr(trader, "analyze_sentiment", lambda *a, **k: result)


def test_opened_trade_round_trips_through_the_log(bot, monkeypatch):
    signal(monkeypatch, 100., 110., .4)
    bot.place_trade("X")
    row = pd.read_csv(bot.filename).iloc[0]
    assert (row.Ticker, row.Type, row.Status, row.PnL, row.Confidence) == ("X", "LONG", "OPEN", 0, .4)
    assert pd.isna(row.Exit_Date)


def test_new_rows_follow_an_existing_files_column_order(bot, monkeypatch):
    header = "Date,Ticker,Type,Entry_Price,Initial_Target,Status,Exit_Price,PnL,Confidence,Exit_Date\n"
    open(bot.filename, "w").write(header)
    signal(monkeypatch, 100., 110., .4)
    bot.place_trade("X")
    row = pd.read_csv(bot.filename).iloc[0]
    assert row.Confidence == .4 and row.PnL == 0 and pd.isna(row.Exit_Date)


@pytest.mark.parametrize("earlier_exit", ["", "2026-01-02"])
def test_stop_loss_closes_and_dates_the_trade(bot, monkeypatch, earlier_exit):
    open(bot.filename, "w").write(
        "Date,Ticker,Type,Entry_Price,Initial_Target,Status,Exit_Price,PnL,Confidence,Exit_Date\n"
        f"2026-01-01,Y,LONG,100,110,CLOSED,110,0.1,0.3,{earlier_exit}\n"
        "2026-01-01,X,LONG,100,110,OPEN,0,0,0.3,\n")
    signal(monkeypatch, 90., 110., .4)
    bot.update_portfolio()
    row = pd.read_csv(bot.filename).iloc[1]
    assert (row.Status, row.Exit_Price) == ("CLOSED", 90)
    assert row.PnL == pytest.approx(-.10)
    assert row.Exit_Date == str(datetime.date.today())


def fake_ticker(monkeypatch, vol=.3, dead_quotes=()):
    expiry = datetime.date.today() + datetime.timedelta(days=14)
    k = np.arange(75., 126.)
    mid = bs_call(100, k, vol, 14 / 365, .045)
    calls = pd.DataFrame(dict(strike=k, bid=mid - .01, ask=mid + .01, volume=5, openInterest=5))
    calls = calls[calls.bid > 0].reset_index(drop=True)
    calls.loc[calls.strike.isin(dead_quotes), "bid"] = 0.0
    monkeypatch.setattr(trader.yf, "Ticker", lambda t: types.SimpleNamespace(
        options=[str(expiry)], history=lambda period: pd.DataFrame({"Close": [100.]}),
        option_chain=lambda d: types.SimpleNamespace(calls=calls)))


def test_chain_without_an_edge_opens_nothing(bot, monkeypatch):
    fake_ticker(monkeypatch)
    bot.place_trade("X")
    assert pd.read_csv(bot.filename).empty


def test_one_sided_quotes_are_ignored(monkeypatch):
    fake_ticker(monkeypatch, dead_quotes=(99., 100., 101.))
    _, strikes, _, _ = trader.fetch_live_option_chain("X")
    assert not set(strikes) & {99., 100., 101.}
    assert len(strikes) > 5


def test_scan_fails_loudly_when_no_market_data_arrives(bot, monkeypatch):
    """Unattended runs must not look successful when every download failed."""
    signal(monkeypatch, None, None, None)
    with pytest.raises(SystemExit, match="No usable market data"):
        trader.scan(bot, ["X", "Y"])


def test_scan_accepts_partial_market_data(bot, monkeypatch):
    monkeypatch.setattr(trader, "analyze_sentiment",
                        lambda t, **k: (100., 110., .4) if t == "Y" else (None, None, None))
    trader.scan(bot, ["X", "Y"])
    assert pd.read_csv(bot.filename).Ticker.tolist() == ["Y"]
