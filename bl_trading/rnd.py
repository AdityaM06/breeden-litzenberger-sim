"""Risk-neutral density extraction (Breeden-Litzenberger). Pure math, no data fetching.

The density is f(K) = e^(rT) * d2C/dK2. Differentiating raw quotes twice amplifies
noise enormously, and smoothing raw prices hard enough to hide the noise flattens the
curvature that *is* the signal. So we smooth in implied-volatility space, where the
curve is nearly flat, then reprice on a fine grid and differentiate that.
"""
import numpy as np
from scipy.stats import norm

MIN_QUOTES = 5
MIN_VOL, MAX_VOL = 0.01, 5.0
MAX_NEGATIVE_MASS = 0.01


def _d1(spot, strike, vol, t, r):
    return (np.log(spot / strike) + (r + vol ** 2 / 2) * t) / (vol * np.sqrt(t))


def bs_call(spot, strike, vol, t, r):
    """Black-Scholes price of a European call."""
    d1 = _d1(spot, strike, vol, t, r)
    return spot * norm.cdf(d1) - strike * np.exp(-r * t) * norm.cdf(d1 - vol * np.sqrt(t))


def implied_vol(price, spot, strike, t, r):
    """Vectorized Black-Scholes implied volatility by bisection; NaN where none exists."""
    price, strike = np.asarray(price, float), np.asarray(strike, float)
    lo, hi = np.full(price.shape, MIN_VOL), np.full(price.shape, MAX_VOL)
    solvable = (price > bs_call(spot, strike, lo, t, r)) & (price < bs_call(spot, strike, hi, t, r))
    for _ in range(50):
        mid = (lo + hi) / 2
        too_low = bs_call(spot, strike, mid, t, r) < price
        lo, hi = np.where(too_low, mid, lo), np.where(too_low, hi, mid)
    return np.where(solvable, (lo + hi) / 2, np.nan)


def _integrate(y, x):
    return float(np.sum((y[1:] + y[:-1]) / 2 * np.diff(x)))


def compute_rnd(strikes, prices, spot, t, r):
    """
    Density implied by one expiration's call mid-prices.

    strikes, prices: matching arrays; spot: underlying price; t: years to expiry;
    r: annual risk-free rate.

    Returns (grid, pdf, consensus_price, confidence): consensus_price is the density's
    peak and confidence the probability of finishing within 3% of it. The grid spans only
    the quoted strikes, so nothing is extrapolated: the pdf integrates to the probability
    those strikes cover, and confidence is a lower bound when they stop short of the 3%.
    Returns four Nones when the chain has too few usable quotes, the fit implies materially
    negative probabilities, or no peak lies inside the quoted strikes. Feed it historical chain snapshots to backtest the signal.
    """
    nothing = (None, None, None, None)
    strikes, prices = np.asarray(strikes, float), np.asarray(prices, float)

    vols = implied_vol(prices, spot, strikes, t, r)
    usable = np.isfinite(vols)
    strikes, vols = strikes[usable], vols[usable]
    if len(np.unique(strikes)) < MIN_QUOTES or not strikes.min() < spot < strikes.max():
        return nothing

    # Weighting by vega makes this a fit to price errors: near-the-money quotes, which
    # pin down volatility well, dominate the deep in/out-of-the-money ones, which don't.
    moneyness = np.log(strikes / spot)
    vega = norm.pdf(_d1(spot, strikes, vols, t, r))
    smile = np.polyfit(moneyness, vols, deg=2, w=vega)

    grid = np.linspace(strikes.min(), strikes.max(), 1000)
    smooth_vols = np.maximum(np.polyval(smile, np.log(grid / spot)), MIN_VOL)
    calls = bs_call(spot, grid, smooth_vols, t, r)
    step = grid[1] - grid[0]
    raw = np.exp(r * t) * np.diff(calls, 2) / step ** 2
    grid = grid[1:-1]

    # A negative density means the fitted prices allow arbitrage, so the fit can't be trusted.
    # Clip only what is negligible.
    pdf = np.maximum(raw, 0)
    if _integrate(pdf - raw, grid) > MAX_NEGATIVE_MASS:
        return nothing

    # A maximum at either edge is just where the quotes stop, not a peak.
    peak = int(np.argmax(pdf))
    if peak in (0, len(pdf) - 1):
        return nothing

    # Deliberately not rescaled to 1: whatever is missing is probability beyond the quoted
    # strikes, and rescaling would credit it to the strikes we happen to see.
    consensus = float(grid[peak])
    near = np.abs(grid - consensus) <= consensus * 0.03
    return grid, pdf, consensus, _integrate(pdf[near], grid[near])
