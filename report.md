# 🚀 Trading Strategy Quantitative Performance Report

> **Period**: `2025-12-25` to `2026-12-30` (370 days / 1.01 yrs) &nbsp;|&nbsp; **Initial Capital**: `$10,000.00` &nbsp;|&nbsp; **Position Sizing**: `2%` &nbsp;|&nbsp; **Benchmark**: `SPY`

## 📝 Simulation Assumptions
- **Mode**: `SimulationMode.CONCURRENT`
- **Position Sizing**: `2.0%`
- **Max Open Positions**: `100`
- **Cash Reserve**: `5.0%`
- **Trading Costs**: `Enabled`
  - Commission: `$0.00/trade`
  - Slippage: `5.0 bps`
  - Short Borrow Rate: `3.0%`

## 💸 Trading Costs & Execution Summary
- **Skipped Trades**: `32`
- **Estimated Exit Dates**: `95` (closed trades logged without one)
- **Total Commissions**: `$0.00`
- **Total Slippage**: `$34.53`
- **Total Borrow Costs**: `$76.82`

> [!WARNING]
> **Strategy Lagged Market**: The bot generated **+2.21%** vs SPY's **+6.86%** (Active lag: **$464.07**).

## 📊 1. Capital & Return Overview

| Metric | Your Bot | S&P 500 (SPY) | Active Spread / Advantage |
| :--- | :--- | :--- | :--- |
| **Ending Equity** | **$10,221.44** | $10,685.51 | **$-464.07** |
| **Net Profit** | **$+221.44** | $+685.51 | **$-464.07** |
| **Cumulative Return** | **+2.21%** | +6.86% | **-4.64%** |
| **CAGR (Annualized)** | **+2.19%** | +6.76% | **-4.58%** |
| **Peak Equity (HWM)** | $10,720.45 | - | - |

## 🎯 2. Trade Execution & Win/Loss Profile

- **Total Trades**: `195` (Closed: `159` | Open Mark-to-Market: `36`)
- **Long Trades**: `134` (Win Rate: `36.57%`) | **Short Trades**: `61` (Win Rate: `47.54%`)

| Trade Metric | Value | Metric | Value |
| :--- | :--- | :--- | :--- |
| **Winning Trades** | `78 (40.00%)` | **Losing Trades** | `99 (50.77%)` |
| **Average Trade Return** | `+1.30%` | **Median Trade Return** | `-0.03%` |
| **Average Win Return** | `+12.94%` | **Average Loss Return** | `-7.62%` |
| **Average Win ($)** | `$22.67` | **Average Loss ($)** | `$15.61` |
| **Payoff Ratio (W/L)** | `1.70x` | **Profit Factor** | `1.14` |
| **Expectancy (%)** | `+1.30%` | **Expectancy ($ / Trade)** | `$+1.15` |
| **Max Consec. Wins** | `8` | **Max Consec. Losses** | `13` |
| **Avg Holding Period** | `89.9 days` | **Trade Frequency** | `16.0/mo (192.5/yr)` |
| **Best Single Trade** | `AMD (+136.43%)` | **Worst Single Trade** | `SNOW (-53.17%)` |

## 🛡️ 3. Risk, Volatility & Tail Metrics

| Risk Metric | Your Bot | S&P 500 (SPY) | Description / Notes |
| :--- | :--- | :--- | :--- |
| **Annualized Volatility (σ)** | `8.11%` | `15.49%` | Total return dispersion |
| **Downside Deviation (σ_down)** | `5.87%` | - | Volatility of negative returns only |
| **Max Drawdown (MDD)** | `-6.88%` | `-11.62%` | Peak-to-trough worst drop |
| **Average Drawdown** | `-1.69%` | - | Mean depth during underwater periods |
| **Max Drawdown Duration** | `70 days` | - | Longest recovery period |
| **Historical VaR (95% / 99%)** | `-0.86%` / `-1.19%` | - | 1-in-20 / 1-in-100 day risk threshold |
| **Conditional VaR (CVaR 95%)** | `-1.13%` | - | Expected loss beyond 95% VaR |
| **Return Skewness / Kurtosis** | `3.18` / `22.82` | - | Right-tail upside vs heavy tail risk |

## ⚖️ 4. Risk-Adjusted Performance Ratios

| Ratio | Your Bot | S&P 500 (SPY) | Target / Guideline |
| :--- | :--- | :--- | :--- |
| **Sharpe Ratio (Annualized)** | **`-0.29`** | `0.15` | `> 1.0` Good, `> 2.0` Excellent |
| **Sortino Ratio (Downside)** | **`-0.39`** | - | `> 1.5` Good, `> 3.0` Excellent |
| **Calmar Ratio (CAGR / MDD)** | `0.32` | - | `> 1.0` Acceptable, `> 3.0` Great |
| **Sterling Ratio** | `1.29` | - | Return per average drawdown |
| **Omega Ratio (Threshold Rf)** | `0.96` | - | `> 1.0` denotes positive strategy edge |
| **Gain-to-Pain Ratio (Schwager)** | `0.05` | - | `> 1.0` Good, `> 2.0` Excellent |
| **Information Ratio (vs SPY)** | `-0.37` | - | `> 0.5` Good, `> 1.0` Elite |
| **Treynor Ratio (CAGR / Beta)** | `-0.07` | - | Excess return per unit of systematic risk |

## 📈 5. Benchmark (SPY) Factor Attribution

| CAPM / Factor Metric | Estimate | Test Stat / P-Value | Interpretation |
| :--- | :--- | :--- | :--- |
| **Beta (β to SPY)** | `0.33` | `SE=0.03 (p=0.000)` | Systematic sensitivity (1.0 = SPY) |
| **Correlation (r) / R²** | `0.62` / `38.78%` | - | Market correlation & % variance explained |
| **Annualized Jensen's Alpha (α)** | `-2.91%` | `t=-0.48 (p=0.635)` | True risk-adjusted alpha over CAPM |
| **Tracking Error** | `12.21%` | - | Annualized excess return volatility |
| **Up / Down Capture** | `30.60%` / `30.35%` | - | % of market up/down movements captured |

## 🔬 6. Statistical Significance & Hypothesis Testing

| Statistical Test | Result / Statistic | P-Value | Verdict (α = 0.05) |
| :--- | :--- | :--- | :--- |
| **Trade Return T-Test (H0: μ ≤ 0)** | `t = +1.097` | `p = 0.1370 (1-tail)` | ❌ Not Significant |
| **95% Confidence Interval for Mean** | `[-1.04%, +3.65%]` | - | Bounds for true average trade return |
| **Binomial Win Rate Test (H0: W ≤ 50%)** | `Wins: 78/195` | `p = 0.9980` | ❌ Not Significant vs Coin Flip |
| **Probabilistic Sharpe Ratio (PSR)** | `40.1%` | `Target SR > 0` | ⚠️ Low Confidence (< 95%) |
| **Min Track Record Length (MinTRL)** | `N/A` | `95% Conf.` | Required sample to prove skill |

## 📐 7. Optimal Position Sizing (Kelly Criterion)

- **Full Kelly Sizing ($K^*$)**: `+4.64%` (Maximum geometric growth)
- **Recommended Half-Kelly Sizing**: `+2.32%` (Institutional risk standard)
- **Current Configured Bet Size**: `2.0%`

> [!NOTE]
> **Conservative Sizing**: Current sizing (`2.0%`) is within safe risk bounds.

## 📋 8. Recent 10 Trades Audit

| # | Date | Ticker | Type | Status | Entry Price | Exit / Current | PnL % | Profit ($) | Equity |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 219 | 2026-12-30 | **TGT** | LONG | `OPEN` | $158.41 | $158.41 | +0.00% | $-0.10 | $10,221.44 |
| 214 | 2026-12-30 | **MRK** | LONG | `OPEN` | $137.20 | $137.20 | +0.00% | $-0.10 | $10,221.44 |
| 217 | 2026-12-30 | **UPS** | LONG | `OPEN` | $114.45 | $114.45 | +0.00% | $-0.10 | $10,221.44 |
| 216 | 2026-12-30 | **JNJ** | LONG | `OPEN` | $257.93 | $257.93 | +0.00% | $-0.10 | $10,221.44 |
| 215 | 2026-12-30 | **PFE** | LONG | `OPEN` | $26.55 | $26.55 | +0.00% | $-0.10 | $10,221.44 |
| 213 | 2026-12-30 | **PLTR** | LONG | `OPEN` | $212.92 | $212.92 | +0.00% | $-0.10 | $10,221.44 |
| 212 | 2026-12-30 | **SLB** | LONG | `OPEN` | $47.07 | $47.07 | +0.00% | $-0.10 | $10,221.44 |
| 226 | 2026-12-30 | **DIS** | LONG | `OPEN` | $134.86 | $134.86 | +0.00% | $-0.10 | $10,221.44 |
| 218 | 2026-12-30 | **CVX** | LONG | `OPEN` | $213.12 | $213.12 | +0.00% | $-0.10 | $10,221.44 |
| 227 | 2026-12-30 | **PDD** | LONG | `OPEN` | $86.02 | $86.02 | +0.00% | $-0.10 | $10,221.44 |
