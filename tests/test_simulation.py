import numpy as np
import pandas as pd
import pytest

from conftest import TODAY, trade, trades

FREE = dict(enable_costs=False)
# $10,000 * 2% position = $200 per trade


@pytest.mark.parametrize("side,exit_price,final", [
    ("LONG", 110., 10_020), ("LONG", 90., 9_980), ("SHORT", 90., 10_020), ("SHORT", 110., 9_980)])
def test_single_trade_profit(simulate, side, exit_price, final):
    r = simulate(trades(trade("2026-02-02", "2026-02-06", side, exit_price)), **FREE)
    assert r.final_equity == pytest.approx(final)


@pytest.mark.parametrize("entry,exit", [
    ("2026-02-07", "2026-02-11"),  # Saturday entry
    ("2026-02-02", "2026-02-07"),  # Saturday exit
    ("2026-02-02", "2026-02-02"),  # same day
    ("2026-02-07", "2026-02-08"),  # both on one weekend
])
def test_awkward_dates_still_execute_and_close(simulate, entry, exit):
    r = simulate(trades(trade(entry, exit)), **FREE)
    assert r.trades.Status.tolist() == ["CLOSED"]
    assert r.final_equity == pytest.approx(10_020)


def test_runs_on_a_weekend(simulate):
    r = simulate(trades(trade("2026-03-07", status="OPEN")), live={"X": 110.},
                 today=pd.Timestamp("2026-03-07"), **FREE)
    assert r.final_equity == pytest.approx(10_020)


def test_costs_are_charged_once(simulate):
    r = simulate(trades(trade("2026-02-02", "2026-02-06", "SHORT", 90.)))
    slippage = 200 * .0005 * 2
    borrow = 200 * .03 / 365.25 * 4
    assert r.final_equity == pytest.approx(10_020 - slippage - borrow)
    assert r.total_slippage_cost == pytest.approx(slippage)
    assert r.total_borrow_cost == pytest.approx(borrow)


def test_borrow_is_charged_for_calendar_days(simulate):
    r = simulate(trades(trade("2026-02-06", "2026-02-09", "SHORT", 100.)))  # Fri -> Mon
    assert r.total_borrow_cost == pytest.approx(200 * .03 / 365.25 * 3)


def test_trade_profits_reconcile_to_equity(simulate):
    rng = np.random.default_rng(0)
    days = pd.bdate_range("2026-01-05", TODAY)
    prices = pd.DataFrame({t: 100 * np.exp(rng.normal(0, .02, len(days)).cumsum()) for t in "ABC"}, index=days)
    rows = []
    for i in range(40):
        a = pd.Timestamp("2026-01-05") + pd.Timedelta(days=int(rng.integers(0, 40)))
        rows.append(trade(a, a + pd.Timedelta(days=int(rng.integers(0, 15))), rng.choice(["LONG", "SHORT"]),
                          float(rng.uniform(80, 120)), rng.choice(list("ABC")), rng.choice(["OPEN", "CLOSED"])))
    r = simulate(trades(*rows), prices=prices, live={t: 105. for t in "ABC"})
    assert len(r.trades) == 40
    assert r.final_equity == pytest.approx(10_000 + r.trades.Profit_Dollars.sum())


def test_market_holiday_uses_last_close(simulate):
    """A weekday with no price bar must not mark the position back to its entry price."""
    days = pd.bdate_range("2026-02-02", TODAY).drop("2026-02-16")
    prices = pd.DataFrame({"X": 120.}, index=days)
    r = simulate(trades(trade("2026-02-02", status="OPEN")), prices=prices, live={"X": 120.}, **FREE)
    eq = r.equity_curve.set_index("Date").Equity
    assert eq["2026-02-16"] == pytest.approx(10_040)


# --- closed trades whose exit date was never logged ---

def test_missing_exit_date_is_matched_to_the_bot_run_with_that_price(simulate):
    days = pd.bdate_range("2026-01-05", TODAY)
    prices = pd.DataFrame({"X": 100., "Z": 100.}, index=days)
    prices.loc["2026-01-20":, "X"] = 105.
    prices.loc["2026-02-10":, "X"] = 110.
    df = trades(trade("2026-01-05"),  # exit price 110
                *(trade(d, status="OPEN", ticker="Z") for d in ("2026-01-12", "2026-01-20", "2026-02-10", "2026-03-02")))
    prices.loc["2026-02-20":, "X"] = 115.
    r = simulate(df, prices=prices, **FREE)
    row = r.trades[r.trades.Ticker == "X"].iloc[0]
    assert row.Exit_Date == pd.Timestamp("2026-02-10")
    assert r.estimated_exit_dates == 1


def test_missing_exit_date_is_before_the_ticker_was_reopened(simulate):
    days = pd.bdate_range("2026-01-05", TODAY)
    prices = pd.DataFrame({"X": 100.}, index=days)
    prices.loc["2026-03-02":, "X"] = 110.
    df = trades(trade("2026-01-05"), trade("2026-01-20", status="OPEN"), trade("2026-03-02", ticker="Z", status="OPEN"))
    r = simulate(df, prices=prices, **FREE)
    assert r.trades[r.trades.Status == "CLOSED"].iloc[0].Exit_Date == pd.Timestamp("2026-01-20")


def test_missing_exit_date_without_prices_uses_next_run(simulate):
    df = trades(trade("2026-01-05"), trade("2026-01-12", ticker="Z", status="OPEN"),
                trade("2026-02-12", ticker="Z", status="OPEN"))
    r = simulate(df, **FREE)
    assert r.trades[r.trades.Ticker == "X"].iloc[0].Exit_Date == pd.Timestamp("2026-01-12")


def test_missing_exit_dates_do_not_lock_up_capital(simulate):
    first = [trade("2026-01-05", ticker=f"A{i}") for i in range(50)]
    second = [trade("2026-02-02", ticker=f"B{i}") for i in range(40)]
    r = simulate(trades(*first, *second), **FREE)
    executed_later = r.trades.Ticker.str.startswith("B").sum()
    assert executed_later == 40


# --- cash reserve ---

def test_entry_costs_do_not_eat_into_the_cash_reserve(simulate):
    r = simulate(trades(*(trade("2026-02-02", ticker=f"T{i}", status="OPEN") for i in range(60))))
    e = r.equity_curve
    assert (e.Cash / e.Equity).min() >= .05 - 1e-9
    assert r.skipped_trades


def test_unrealized_gains_do_not_release_the_cash_reserve(simulate):
    days = pd.bdate_range("2026-02-02", TODAY)
    prices = pd.DataFrame({f"T{i}": 150. for i in range(60)}, index=days)
    prices.iloc[0] = 100.
    prices.loc[:, [f"T{i}" for i in range(40, 60)]] = 100.
    first = [trade("2026-02-02", ticker=f"T{i}", status="OPEN") for i in range(40)]
    later = [trade("2026-02-10", ticker=f"T{i}", status="OPEN") for i in range(40, 60)]
    r = simulate(trades(*first, *later), prices=prices)
    e = r.equity_curve
    assert (e.Cash / e.Equity).min() >= .05 - 1e-9
    assert len(r.trades) > 40  # cash above the reserve is still usable
