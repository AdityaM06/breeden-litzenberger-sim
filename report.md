# 🚀 Trading Strategy Quantitative Performance Report

> **Period**: `2025-12-25` to `2026-12-24` (364 days / 1.00 yrs) &nbsp;|&nbsp; **Initial Capital**: `$10,000.00` &nbsp;|&nbsp; **Position Sizing**: `2%` &nbsp;|&nbsp; **Benchmark**: `SPY`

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
- **Skipped Trades**: `26`
- **Estimated Exit Dates**: `95` (closed trades logged without one)
- **Total Commissions**: `$0.00`
- **Total Slippage**: `$29.23`
- **Total Borrow Costs**: `$77.45`

> [!WARNING]
> **Strategy Lagged Market**: The bot generated **+2.85%** vs SPY's **+8.41%** (Active lag: **$556.51**).

## 📊 1. Capital & Return Overview

| Metric | Your Bot | S&P 500 (SPY) | Active Spread / Advantage |
| :--- | :--- | :--- | :--- |
| **Ending Equity** | **$10,284.54** | $10,841.04 | **$-556.51** |
| **Net Profit** | **$+284.54** | $+841.04 | **$-556.51** |
| **Cumulative Return** | **+2.85%** | +8.41% | **-5.57%** |
| **CAGR (Annualized)** | **+2.86%** | +8.44% | **-5.59%** |
| **Peak Equity (HWM)** | $10,837.76 | - | - |

## 🎯 2. Trade Execution & Win/Loss Profile

- **Total Trades**: `155` (Closed: `140` | Open Mark-to-Market: `15`)
- **Long Trades**: `94` (Win Rate: `47.87%`) | **Short Trades**: `61` (Win Rate: `36.07%`)

| Trade Metric | Value | Metric | Value |
| :--- | :--- | :--- | :--- |
| **Winning Trades** | `67 (43.23%)` | **Losing Trades** | `81 (52.26%)` |
| **Average Trade Return** | `+1.08%` | **Median Trade Return** | `-0.76%` |
| **Average Win Return** | `+14.06%` | **Average Loss Return** | `-9.58%` |
| **Average Win ($)** | `$27.41` | **Average Loss ($)** | `$19.15` |
| **Payoff Ratio (W/L)** | `1.47x` | **Profit Factor** | `1.18` |
| **Expectancy (%)** | `+1.08%` | **Expectancy ($ / Trade)** | `$+1.84` |
| **Max Consec. Wins** | `6` | **Max Consec. Losses** | `7` |
| **Avg Holding Period** | `111.1 days` | **Trade Frequency** | `13.0/mo (155.5/yr)` |
| **Best Single Trade** | `AMD (+136.43%)` | **Worst Single Trade** | `SNOW (-53.17%)` |

## 🛡️ 3. Risk, Volatility & Tail Metrics

| Risk Metric | Your Bot | S&P 500 (SPY) | Description / Notes |
| :--- | :--- | :--- | :--- |
| **Annualized Volatility (σ)** | `8.00%` | `15.58%` | Total return dispersion |
| **Downside Deviation (σ_down)** | `5.79%` | - | Volatility of negative returns only |
| **Max Drawdown (MDD)** | `-7.50%` | `-11.62%` | Peak-to-trough worst drop |
| **Average Drawdown** | `-1.70%` | - | Mean depth during underwater periods |
| **Max Drawdown Duration** | `126 days` | - | Longest recovery period |
| **Historical VaR (95% / 99%)** | `-0.82%` / `-1.20%` | - | 1-in-20 / 1-in-100 day risk threshold |
| **Conditional VaR (CVaR 95%)** | `-1.13%` | - | Expected loss beyond 95% VaR |
| **Return Skewness / Kurtosis** | `2.85` / `19.21` | - | Right-tail upside vs heavy tail risk |

## ⚖️ 4. Risk-Adjusted Performance Ratios

| Ratio | Your Bot | S&P 500 (SPY) | Target / Guideline |
| :--- | :--- | :--- | :--- |
| **Sharpe Ratio (Annualized)** | **`-0.21`** | `0.25` | `> 1.0` Good, `> 2.0` Excellent |
| **Sortino Ratio (Downside)** | **`-0.28`** | - | `> 1.5` Good, `> 3.0` Excellent |
| **Calmar Ratio (CAGR / MDD)** | `0.38` | - | `> 1.0` Acceptable, `> 3.0` Great |
| **Sterling Ratio** | `1.68` | - | Return per average drawdown |
| **Omega Ratio (Threshold Rf)** | `0.97` | - | `> 1.0` denotes positive strategy edge |
| **Gain-to-Pain Ratio (Schwager)** | `0.07` | - | `> 1.0` Good, `> 2.0` Excellent |
| **Information Ratio (vs SPY)** | `-0.46` | - | `> 0.5` Good, `> 1.0` Elite |
| **Treynor Ratio (CAGR / Beta)** | `-0.05` | - | Excess return per unit of systematic risk |

## 📈 5. Benchmark (SPY) Factor Attribution

| CAPM / Factor Metric | Estimate | Test Stat / P-Value | Interpretation |
| :--- | :--- | :--- | :--- |
| **Beta (β to SPY)** | `0.33` | `SE=0.02 (p=0.000)` | Systematic sensitivity (1.0 = SPY) |
| **Correlation (r) / R²** | `0.65` / `42.36%` | - | Market correlation & % variance explained |
| **Annualized Jensen's Alpha (α)** | `-2.83%` | `t=-0.48 (p=0.633)` | True risk-adjusted alpha over CAPM |
| **Tracking Error** | `12.02%` | - | Annualized excess return volatility |
| **Up / Down Capture** | `32.48%` / `32.26%` | - | % of market up/down movements captured |

## 🔬 6. Statistical Significance & Hypothesis Testing

| Statistical Test | Result / Statistic | P-Value | Verdict (α = 0.05) |
| :--- | :--- | :--- | :--- |
| **Trade Return T-Test (H0: μ ≤ 0)** | `t = +0.738` | `p = 0.2307 (1-tail)` | ❌ Not Significant |
| **95% Confidence Interval for Mean** | `[-1.80%, +3.95%]` | - | Bounds for true average trade return |
| **Binomial Win Rate Test (H0: W ≤ 50%)** | `Wins: 67/155` | `p = 0.9616` | ❌ Not Significant vs Coin Flip |
| **Probabilistic Sharpe Ratio (PSR)** | `43.4%` | `Target SR > 0` | ⚠️ Low Confidence (< 95%) |
| **Min Track Record Length (MinTRL)** | `N/A` | `95% Conf.` | Required sample to prove skill |

## 📐 7. Optimal Position Sizing (Kelly Criterion)

- **Full Kelly Sizing ($K^*$)**: `+4.57%` (Maximum geometric growth)
- **Recommended Half-Kelly Sizing**: `+2.29%` (Institutional risk standard)
- **Current Configured Bet Size**: `2.0%`

> [!NOTE]
> **Conservative Sizing**: Current sizing (`2.0%`) is within safe risk bounds.

## 📋 8. Recent 10 Trades Audit

| # | Date | Ticker | Type | Status | Entry Price | Exit / Current | PnL % | Profit ($) | Equity |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 170 | 2026-12-23 | **CIEN** | SHORT | `OPEN` | $274.38 | $267.35 | +2.56% | $+5.14 | $10,284.54 |
| 169 | 2026-12-23 | **BE** | SHORT | `OPEN` | $217.51 | $212.42 | +2.34% | $+4.69 | $10,284.54 |
| 174 | 2026-12-23 | **KO** | LONG | `CLOSED` | $93.59 | $94.07 | +0.51% | $+0.85 | $10,268.09 |
| 171 | 2026-12-23 | **MARA** | SHORT | `OPEN` | $4.77 | $4.90 | -2.73% | $-5.72 | $10,284.54 |
| 180 | 2026-12-24 | **SHOP** | LONG | `OPEN` | $179.99 | $179.99 | +0.00% | $-0.10 | $10,284.54 |
| 176 | 2026-12-24 | **RIOT** | LONG | `OPEN` | $17.63 | $17.63 | +0.00% | $-0.10 | $10,284.54 |
| 177 | 2026-12-24 | **MA** | SHORT | `OPEN` | $685.49 | $685.49 | +0.00% | $-0.10 | $10,284.54 |
| 178 | 2026-12-24 | **TGT** | LONG | `OPEN` | $157.95 | $157.95 | +0.00% | $-0.10 | $10,284.54 |
| 179 | 2026-12-24 | **PEP** | SHORT | `OPEN` | $141.93 | $141.93 | +0.00% | $-0.10 | $10,284.54 |
| 181 | 2026-12-24 | **AMC** | SHORT | `OPEN` | $3.91 | $3.91 | +0.00% | $-0.10 | $10,284.54 |
