# 🚀 Trading Strategy Quantitative Performance Report

> **Period**: `2025-12-25` to `2026-12-23` (363 days / 0.99 yrs) &nbsp;|&nbsp; **Initial Capital**: `$10,000.00` &nbsp;|&nbsp; **Position Sizing**: `2%` &nbsp;|&nbsp; **Benchmark**: `SPY`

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
- **Skipped Trades**: `23`
- **Estimated Exit Dates**: `95` (closed trades logged without one)
- **Total Commissions**: `$0.00`
- **Total Slippage**: `$28.47`
- **Total Borrow Costs**: `$72.29`

> [!WARNING]
> **Strategy Lagged Market**: The bot generated **+1.15%** vs SPY's **+7.56%** (Active lag: **$641.53**).

## 📊 1. Capital & Return Overview

| Metric | Your Bot | S&P 500 (SPY) | Active Spread / Advantage |
| :--- | :--- | :--- | :--- |
| **Ending Equity** | **$10,114.71** | $10,756.24 | **$-641.53** |
| **Net Profit** | **$+114.71** | $+756.24 | **$-641.53** |
| **Cumulative Return** | **+1.15%** | +7.56% | **-6.42%** |
| **CAGR (Annualized)** | **+1.15%** | +7.61% | **-6.46%** |
| **Peak Equity (HWM)** | $10,525.06 | - | - |

## 🎯 2. Trade Execution & Win/Loss Profile

- **Total Trades**: `152` (Closed: `139` | Open Mark-to-Market: `13`)
- **Long Trades**: `95` (Win Rate: `43.16%`) | **Short Trades**: `57` (Win Rate: `36.84%`)

| Trade Metric | Value | Metric | Value |
| :--- | :--- | :--- | :--- |
| **Winning Trades** | `62 (40.79%)` | **Losing Trades** | `83 (54.61%)` |
| **Average Trade Return** | `+0.61%` | **Median Trade Return** | `-2.71%` |
| **Average Win Return** | `+14.47%` | **Average Loss Return** | `-9.69%` |
| **Average Win ($)** | `$27.72` | **Average Loss ($)** | `$19.31` |
| **Payoff Ratio (W/L)** | `1.49x` | **Profit Factor** | `1.07` |
| **Expectancy (%)** | `+0.61%` | **Expectancy ($ / Trade)** | `$+0.76` |
| **Max Consec. Wins** | `10` | **Max Consec. Losses** | `7` |
| **Avg Holding Period** | `113.3 days` | **Trade Frequency** | `12.7/mo (152.9/yr)` |
| **Best Single Trade** | `AMD (+136.43%)` | **Worst Single Trade** | `SNOW (-53.17%)` |

## 🛡️ 3. Risk, Volatility & Tail Metrics

| Risk Metric | Your Bot | S&P 500 (SPY) | Description / Notes |
| :--- | :--- | :--- | :--- |
| **Annualized Volatility (σ)** | `7.79%` | `15.57%` | Total return dispersion |
| **Downside Deviation (σ_down)** | `5.60%` | - | Volatility of negative returns only |
| **Max Drawdown (MDD)** | `-6.41%` | `-11.62%` | Peak-to-trough worst drop |
| **Average Drawdown** | `-1.67%` | - | Mean depth during underwater periods |
| **Max Drawdown Duration** | `125 days` | - | Longest recovery period |
| **Historical VaR (95% / 99%)** | `-0.76%` / `-1.15%` | - | 1-in-20 / 1-in-100 day risk threshold |
| **Conditional VaR (CVaR 95%)** | `-1.08%` | - | Expected loss beyond 95% VaR |
| **Return Skewness / Kurtosis** | `2.95` / `20.09` | - | Right-tail upside vs heavy tail risk |

## ⚖️ 4. Risk-Adjusted Performance Ratios

| Ratio | Your Bot | S&P 500 (SPY) | Target / Guideline |
| :--- | :--- | :--- | :--- |
| **Sharpe Ratio (Annualized)** | **`-0.43`** | `0.20` | `> 1.0` Good, `> 2.0` Excellent |
| **Sortino Ratio (Downside)** | **`-0.60`** | - | `> 1.5` Good, `> 3.0` Excellent |
| **Calmar Ratio (CAGR / MDD)** | `0.18` | - | `> 1.0` Acceptable, `> 3.0` Great |
| **Sterling Ratio** | `0.69` | - | Return per average drawdown |
| **Omega Ratio (Threshold Rf)** | `0.94` | - | `> 1.0` denotes positive strategy edge |
| **Gain-to-Pain Ratio (Schwager)** | `0.03` | - | `> 1.0` Good, `> 2.0` Excellent |
| **Information Ratio (vs SPY)** | `-0.56` | - | `> 0.5` Good, `> 1.0` Elite |
| **Treynor Ratio (CAGR / Beta)** | `-0.10` | - | Excess return per unit of systematic risk |

## 📈 5. Benchmark (SPY) Factor Attribution

| CAPM / Factor Metric | Estimate | Test Stat / P-Value | Interpretation |
| :--- | :--- | :--- | :--- |
| **Beta (β to SPY)** | `0.35` | `SE=0.02 (p=0.000)` | Systematic sensitivity (1.0 = SPY) |
| **Correlation (r) / R²** | `0.70` / `49.01%` | - | Market correlation & % variance explained |
| **Annualized Jensen's Alpha (α)** | `-4.22%` | `t=-0.78 (p=0.434)` | True risk-adjusted alpha over CAPM |
| **Tracking Error** | `11.54%` | - | Annualized excess return volatility |
| **Up / Down Capture** | `32.74%` / `34.29%` | - | % of market up/down movements captured |

## 🔬 6. Statistical Significance & Hypothesis Testing

| Statistical Test | Result / Statistic | P-Value | Verdict (α = 0.05) |
| :--- | :--- | :--- | :--- |
| **Trade Return T-Test (H0: μ ≤ 0)** | `t = +0.414` | `p = 0.3397 (1-tail)` | ❌ Not Significant |
| **95% Confidence Interval for Mean** | `[-2.29%, +3.50%]` | - | Bounds for true average trade return |
| **Binomial Win Rate Test (H0: W ≤ 50%)** | `Wins: 62/152` | `p = 0.9908` | ❌ Not Significant vs Coin Flip |
| **Probabilistic Sharpe Ratio (PSR)** | `35.1%` | `Target SR > 0` | ⚠️ Low Confidence (< 95%) |
| **Min Track Record Length (MinTRL)** | `N/A` | `95% Conf.` | Required sample to prove skill |

## 📐 7. Optimal Position Sizing (Kelly Criterion)

- **Full Kelly Sizing ($K^*$)**: `+1.11%` (Maximum geometric growth)
- **Recommended Half-Kelly Sizing**: `+0.56%` (Institutional risk standard)
- **Current Configured Bet Size**: `2.0%`

> [!WARNING]
> **Over-Betting Alert**: Current bet size (`2.0%`) exceeds Full Kelly (`1.11%`), creating elevated risk of drawdown/ruin.

## 📋 8. Recent 10 Trades Audit

| # | Date | Ticker | Type | Status | Entry Price | Exit / Current | PnL % | Profit ($) | Equity |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 164 | 2026-12-22 | **AMC** | SHORT | `OPEN` | $3.62 | $3.77 | -4.00% | $-8.21 | $10,114.71 |
| 165 | 2026-12-22 | **PLTR** | LONG | `CLOSED` | $203.92 | $207.83 | +1.92% | $+3.68 | $10,126.78 |
| 166 | 2026-12-22 | **DKNG** | LONG | `OPEN` | $17.08 | $17.25 | +1.02% | $+1.97 | $10,114.71 |
| 174 | 2026-12-23 | **MARA** | SHORT | `OPEN` | $4.77 | $4.77 | +0.00% | $-0.10 | $10,114.71 |
| 169 | 2026-12-23 | **CIEN** | SHORT | `OPEN` | $274.38 | $274.38 | +0.00% | $-0.10 | $10,114.71 |
| 170 | 2026-12-23 | **ARKK** | SHORT | `OPEN` | $76.75 | $76.74 | +0.01% | $-0.07 | $10,114.71 |
| 171 | 2026-12-23 | **KO** | LONG | `OPEN` | $93.59 | $93.59 | +0.00% | $-0.10 | $10,114.71 |
| 172 | 2026-12-23 | **LYFT** | LONG | `OPEN` | $15.60 | $15.60 | +0.00% | $-0.10 | $10,114.71 |
| 173 | 2026-12-23 | **DDOG** | SHORT | `OPEN` | $195.20 | $195.20 | +0.00% | $-0.10 | $10,114.71 |
| 175 | 2026-12-23 | **BE** | SHORT | `OPEN` | $217.51 | $217.51 | +0.00% | $-0.10 | $10,114.71 |
