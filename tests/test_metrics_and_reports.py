import re
from dataclasses import asdict

import numpy as np
import pandas as pd
import pytest
from scipy import stats

from bl_trading.config import SimulationMode, TradingConfig
from bl_trading.data import load_trade_data
from bl_trading.metrics import calculate_metrics
from bl_trading.reports import build_html_report, build_markdown_report, build_text_report
from conftest import TODAY, trade, trades


@pytest.fixture
def spy():
    days = pd.bdate_range("2026-01-05", TODAY)
    r = np.random.default_rng(3).normal(.0005, .01, len(days))
    return pd.DataFrame({"Close": 500 * np.cumprod(1 + r)}, index=days)


@pytest.fixture
def result(simulate, spy):
    """49 of the 50 trades fit; all hold SPY itself."""
    x = spy.Close / spy.Close.iloc[0] * 100
    rows = [trade("2026-01-05", ticker=f"T{i}", status="OPEN") for i in range(50)]
    for i, row in enumerate(rows):
        row["Entry_Price"] += i / 1000  # so that trade returns are not all identical
    prices = pd.DataFrame({f"T{i}": x for i in range(50)})
    return simulate(trades(*rows), prices=prices, live={c: x.iloc[-1] for c in prices}, spy=spy)


def test_beta_and_correlation_of_a_portfolio_holding_spy(result):
    m = calculate_metrics(result, TradingConfig())
    assert m.beta == pytest.approx(.95, abs=.02)  # 5% cash reserve
    assert m.correlation == pytest.approx(1, abs=.001)


def test_skipped_trades_is_a_count(result):
    m = calculate_metrics(result, TradingConfig())
    assert m.skipped_trades == len(result.skipped_trades) > 0


def test_costs_reach_the_metrics(result):
    m = calculate_metrics(result, TradingConfig())
    assert m.total_costs == pytest.approx(result.trades.Costs.sum())
    assert m.total_costs > 0


def test_probabilistic_sharpe_uses_the_daily_return_sample(result):
    config = TradingConfig()
    m = calculate_metrics(result, config)
    equity = [config.starting_capital, *result.equity_curve.Equity]
    r = pd.Series(equity).pct_change().dropna()
    sr = (r.mean() - config.risk_free_rate_daily) / r.std(ddof=1)
    var = 1 - stats.skew(r) * sr + (stats.kurtosis(r) + 2) / 4 * sr ** 2
    assert m.psr == pytest.approx(stats.norm.cdf(sr * np.sqrt((len(r) - 1) / var)))


def build_all(result, config):
    m = asdict(calculate_metrics(result, config))
    eq, bench = result.equity_curve.Equity.tolist(), result.benchmark_curve.Benchmark_Equity.tolist()
    return {"text": build_text_report(m, config), "md": build_markdown_report(m, result.trades, config),
            "html": build_html_report(m, result.trades, eq, bench, config)}


def plain(s):
    return re.sub(r"<[^>]+>|[*`]", "", s)


@pytest.mark.parametrize("kind", ["text", "md", "html"])
def test_reports_show_real_costs_and_counts(result, kind):
    config = TradingConfig()
    m = calculate_metrics(result, config)
    out = plain(build_all(result, config)[kind])
    assert re.search(r"(Trading Costs|Costs Enabled|Trading Costs Enabled):\s+(Yes|Enabled)", out)
    assert re.search(rf"Skipped Trades:\s+{m.skipped_trades}\b", out)
    assert re.search(rf"Slippage:\s+\${m.total_slippage_cost:,.2f}", out)
    assert re.search(r"Borrow Rate:\s+3\.0%", out)
    assert re.search(r"Estimated Exit Dates:\s+0\b", out)
    assert "Timestamp(" not in out


@pytest.mark.parametrize("kind", ["text", "md", "html"])
def test_reports_label_daily_risk_as_daily(result, kind):
    out = plain(build_all(result, TradingConfig())[kind])
    assert not re.search(r"\d+ trades\s+(-|\|)\s+.*Longest recovery", out)
    assert not re.search(r"Max Recovery Span: \d+ trades", out)
    assert not re.search(r"VaR \(\d+% per trade\)", out)


def test_sequential_mode_still_runs(simulate, spy):
    config = TradingConfig(simulation_mode=SimulationMode.SEQUENTIAL)
    r = simulate(trades(trade("2026-02-02", "2026-02-06")), spy=spy, simulation_mode=config.simulation_mode)
    assert calculate_metrics(r, config).num_wins == 1


def test_loader_warns_when_logged_pnl_disagrees_with_prices(tmp_path):
    f = tmp_path / "t.csv"
    f.write_text("Date,Ticker,Type,Entry_Price,Status,Exit_Price,PnL,Exit_Date\n"
                 "2026-01-05,X,LONG,100,CLOSED,110,0.5,2026-01-06\n")
    with pytest.warns(UserWarning, match="PnL deviation"):
        load_trade_data(TradingConfig(trade_file=str(f)))


def test_committed_trade_log_is_well_formed():
    from pathlib import Path
    df = pd.read_csv(Path(__file__).resolve().parent.parent / "dynamic_trades_2.0.csv")
    assert not df.duplicated(["Date", "Ticker", "Type", "Entry_Price"]).any()
    assert pd.to_datetime(df.Exit_Date, format="%Y-%m-%d", errors="raise").notna().sum() > 0
    assert df.Confidence.between(.15, 1).all() and df.PnL.notna().all()


def test_track_record_badge_reflects_the_data(result):
    m = asdict(calculate_metrics(result, TradingConfig()))
    for needed, badge in [(m["return_observations"] + 1, "Insufficient Track Record"),
                          (m["return_observations"] - 1, "Track Record Sufficient"),
                          (np.inf, "Insufficient Track Record"), (np.nan, "Insufficient Track Record")]:
        html = build_html_report({**m, "min_trl": needed}, result.trades, [1, 2], [1, 2], TradingConfig())
        assert badge in html
        assert ("Track Record Sufficient" in html) == (badge == "Track Record Sufficient")


def test_first_day_loss_counts_as_drawdown(simulate):
    r = simulate(trades(trade("2026-03-05", "2026-03-05", exit_price=50.)), enable_costs=False)
    m = calculate_metrics(r, TradingConfig(enable_costs=False))
    assert r.equity_curve.Equity.tolist() == [9_900, 9_900]
    assert m.max_drawdown == pytest.approx(-.01)
    assert m.peak_equity == 10_000
    assert m.ann_volatility > 0
    assert len(m.drawdown_series) == len(r.equity_curve)  # plotted against the equity curve
