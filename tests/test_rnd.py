"""The density extraction is checked against models whose density is known exactly."""
import numpy as np
import pytest
from scipy.stats import norm

from bl_trading.rnd import bs_call, compute_rnd

R = 0.045


def lognormal_mode(spot, vol, t):
    return spot * np.exp((R - 1.5 * vol ** 2) * t)


def lognormal_prob(lo, hi, spot, vol, t):
    mu = np.log(spot) + (R - vol ** 2 / 2) * t
    return norm.cdf((np.log(hi) - mu) / (vol * t ** 0.5)) - norm.cdf((np.log(lo) - mu) / (vol * t ** 0.5))


CASES = [(100, .30, 1.0, 14), (100, .30, 2.5, 21), (20, .50, .5, 14),
         (200, .30, 2.5, 14), (600, .18, 5.0, 21), (600, .18, 1.0, 14)]


@pytest.mark.parametrize("spot,vol,step,days", CASES)
def test_recovers_black_scholes_mode(spot, vol, step, days):
    t = days / 365
    k = np.arange(spot * .75, spot * 1.25, step)
    _, _, mode, _ = compute_rnd(k, bs_call(spot, k, vol, t, R), spot, t, R)
    assert mode == pytest.approx(lognormal_mode(spot, vol, t), rel=.005)


@pytest.mark.parametrize("spot,vol,step,days", CASES)
def test_confidence_matches_true_probability(spot, vol, step, days):
    t = days / 365
    k = np.arange(spot * .75, spot * 1.25, step)
    _, _, mode, confidence = compute_rnd(k, bs_call(spot, k, vol, t, R), spot, t, R)
    assert confidence == pytest.approx(lognormal_prob(mode * .97, mode * 1.03, spot, vol, t), abs=.02)


def test_density_is_nonnegative_and_integrates_to_one():
    k = np.arange(75., 126.)
    grid, pdf, _, _ = compute_rnd(k, bs_call(100, k, .3, .05, R), 100, .05, R)
    assert pdf.min() >= 0
    assert np.sum((pdf[1:] + pdf[:-1]) / 2 * np.diff(grid)) == pytest.approx(1)


def test_recovers_mode_under_volatility_skew():
    spot, t = 100., 21 / 365
    smile = lambda k: .30 - .35 * np.log(k / spot) + .8 * np.log(k / spot) ** 2
    fine = np.linspace(80, 120, 4001)
    truth = np.gradient(np.gradient(bs_call(spot, fine, smile(fine), t, R), fine), fine)[5:-5]
    k = np.arange(75., 126.)
    _, _, mode, _ = compute_rnd(k, bs_call(spot, k, smile(k), t, R), spot, t, R)
    assert mode == pytest.approx(fine[5:-5][truth.argmax()], rel=.01)


def test_quote_noise_does_not_create_a_trade_signal():
    """Realistic quote noise on a chain with no edge must stay under the 2% entry threshold."""
    rng = np.random.default_rng(0)
    k, t = np.arange(75., 126.), 14 / 365
    clean = bs_call(100, k, .3, t, R)
    gaps = []
    for _ in range(100):
        noisy = np.round(clean * (1 + rng.normal(0, .01, k.size)) + rng.normal(0, .01, k.size), 2)
        _, _, mode, _ = compute_rnd(k[noisy > .01], noisy[noisy > .01], 100, t, R)
        gaps.append(abs(mode / 100 - 1))
    assert np.mean(np.array(gaps) > .02) <= .02


def test_too_few_usable_quotes_returns_none():
    k = np.array([95., 100., 105.])
    assert compute_rnd(k, bs_call(100, k, .3, .05, R), 100, .05, R) == (None,) * 4
    k = np.arange(80., 121.)  # quotes below intrinsic have no implied vol
    assert compute_rnd(k, np.maximum(100 - k, 0) * .5, 100, .05, R) == (None,) * 4
