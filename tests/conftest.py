import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import bl_trading.simulation as simulation
from bl_trading.config import TradingConfig

TODAY = pd.Timestamp("2026-03-06")  # a Friday


@pytest.fixture
def simulate(monkeypatch):
    """Run the simulator offline. `prices` is a date-indexed frame of closes."""

    def run(trades, prices=None, live=None, spy=None, today=TODAY, **config):
        monkeypatch.setattr(simulation, "fetch_historical_prices",
                            lambda *a, **k: pd.DataFrame() if prices is None else prices.copy())
        monkeypatch.setattr(simulation, "fetch_current_prices", lambda *a, **k: live or {})
        monkeypatch.setattr(simulation, "_today", lambda: today)
        return simulation.run_simulation(
            trades, TradingConfig(**config), pd.DataFrame() if spy is None else spy)

    return run


def trade(entry, exit=None, side="LONG", exit_price=110.0, ticker="X", status="CLOSED"):
    closed = status == "CLOSED"
    sign = 1 if side == "LONG" else -1
    return {
        "Date": pd.Timestamp(entry), "Ticker": ticker, "Type": side, "Entry_Price": 100.0,
        "Status": status, "Exit_Price": exit_price if closed else 0.0,
        "Exit_Date": pd.Timestamp(exit) if exit else pd.NaT,
        "PnL": sign * (exit_price - 100) / 100 if closed else 0.0,
    }


def trades(*rows):
    return pd.DataFrame(list(rows))
