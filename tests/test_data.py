import pandas as pd
import pytest

from bl_trading import data

DAYS = pd.to_datetime(["2026-03-04", "2026-03-05", "2026-03-06"])


def quotes(*tickers, flat=False):
    """What yf.download(group_by="ticker") returns; versions before 0.2.47 were flat for one ticker."""
    columns = {(t, "Close"): [100., 101., 102. + i] for i, t in enumerate(tickers)}
    frame = pd.DataFrame(columns, index=DAYS)
    return frame.droplevel(0, axis=1) if flat else frame


@pytest.mark.parametrize("flat", [False, True])
def test_latest_price_of_a_single_ticker(monkeypatch, flat):
    monkeypatch.setattr(data.yf, "download", lambda *a, **k: quotes("X", flat=flat))
    assert data.fetch_current_prices(["X"]) == {"X": 102.}


def test_latest_prices_skip_tickers_without_data(monkeypatch, capsys):
    frame = quotes("X", "Y", "GONE")
    frame["GONE"] = float("nan")
    monkeypatch.setattr(data.yf, "download", lambda *a, **k: frame)
    assert data.fetch_current_prices(["X", "Y", "GONE"]) == {"X": 102., "Y": 103.}
    assert "GONE" in capsys.readouterr().out
