# 🚀 Trading Strategy Quantitative Performance Report

> **Period**: `2025-12-25` to `2027-01-01` (372 days / 1.02 yrs) &nbsp;|&nbsp; **Initial Capital**: `$10,000.00` &nbsp;|&nbsp; **Position Sizing**: `2%` &nbsp;|&nbsp; **Benchmark**: `SPY`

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
- **Skipped Trades**: `33`
- **Estimated Exit Dates**: `95` (closed trades logged without one)
- **Total Commissions**: `$0.00`
- **Total Slippage**: `$39.02`
- **Total Borrow Costs**: `$75.89`

> [!WARNING]
> **Strategy Lagged Market**: The bot generated **+3.38%** vs SPY's **+5.95%** (Active lag: **$256.62**).

## 📊 1. Capital & Return Overview

| Metric | Your Bot | S&P 500 (SPY) | Active Spread / Advantage |
| :--- | :--- | :--- | :--- |
| **Ending Equity** | **$10,338.09** | $10,594.71 | **$-256.62** |
| **Net Profit** | **$+338.09** | $+594.71 | **$-256.62** |
| **Cumulative Return** | **+3.38%** | +5.95% | **-2.57%** |
| **CAGR (Annualized)** | **+3.32%** | +5.84% | **-2.52%** |
| **Peak Equity (HWM)** | $10,847.95 | - | - |

## 🎯 2. Trade Execution & Win/Loss Profile

- **Total Trades**: `204` (Closed: `191` | Open Mark-to-Market: `13`)
- **Long Trades**: `136` (Win Rate: `39.71%`) | **Short Trades**: `68` (Win Rate: `45.59%`)

| Trade Metric | Value | Metric | Value |
| :--- | :--- | :--- | :--- |
| **Winning Trades** | `85 (41.67%)` | **Losing Trades** | `108 (52.94%)` |
| **Average Trade Return** | `+1.35%` | **Median Trade Return** | `-0.21%` |
| **Average Win Return** | `+12.20%` | **Average Loss Return** | `-7.05%` |
| **Average Win ($)** | `$21.83` | **Average Loss ($)** | `$14.04` |
| **Payoff Ratio (W/L)** | `1.73x` | **Profit Factor** | `1.22` |
| **Expectancy (%)** | `+1.35%` | **Expectancy ($ / Trade)** | `$+1.66` |
| **Max Consec. Wins** | `5` | **Max Consec. Losses** | `9` |
| **Avg Holding Period** | `84.9 days` | **Trade Frequency** | `16.7/mo (200.3/yr)` |
| **Best Single Trade** | `AMD (+136.43%)` | **Worst Single Trade** | `SNOW (-53.17%)` |

## 🛡️ 3. Risk, Volatility & Tail Metrics

| Risk Metric | Your Bot | S&P 500 (SPY) | Description / Notes |
| :--- | :--- | :--- | :--- |
| **Annualized Volatility (σ)** | `8.34%` | `15.46%` | Total return dispersion |
| **Downside Deviation (σ_down)** | `5.97%` | - | Volatility of negative returns only |
| **Max Drawdown (MDD)** | `-6.78%` | `-11.62%` | Peak-to-trough worst drop |
| **Average Drawdown** | `-1.65%` | - | Mean depth during underwater periods |
| **Max Drawdown Duration** | `69 days` | - | Longest recovery period |
| **Historical VaR (95% / 99%)** | `-0.86%` / `-1.28%` | - | 1-in-20 / 1-in-100 day risk threshold |
| **Conditional VaR (CVaR 95%)** | `-1.16%` | - | Expected loss beyond 95% VaR |
| **Return Skewness / Kurtosis** | `3.22` / `23.67` | - | Right-tail upside vs heavy tail risk |

## ⚖️ 4. Risk-Adjusted Performance Ratios

| Ratio | Your Bot | S&P 500 (SPY) | Target / Guideline |
| :--- | :--- | :--- | :--- |
| **Sharpe Ratio (Annualized)** | **`-0.14`** | `0.09` | `> 1.0` Good, `> 2.0` Excellent |
| **Sortino Ratio (Downside)** | **`-0.20`** | - | `> 1.5` Good, `> 3.0` Excellent |
| **Calmar Ratio (CAGR / MDD)** | `0.49` | - | `> 1.0` Acceptable, `> 3.0` Great |
| **Sterling Ratio** | `2.01` | - | Return per average drawdown |
| **Omega Ratio (Threshold Rf)** | `0.98` | - | `> 1.0` denotes positive strategy edge |
| **Gain-to-Pain Ratio (Schwager)** | `0.07` | - | `> 1.0` Good, `> 2.0` Excellent |
| **Information Ratio (vs SPY)** | `-0.21` | - | `> 0.5` Good, `> 1.0` Elite |
| **Treynor Ratio (CAGR / Beta)** | `-0.03` | - | Excess return per unit of systematic risk |

## 📈 5. Benchmark (SPY) Factor Attribution

| CAPM / Factor Metric | Estimate | Test Stat / P-Value | Interpretation |
| :--- | :--- | :--- | :--- |
| **Beta (β to SPY)** | `0.35` | `SE=0.03 (p=0.000)` | Systematic sensitivity (1.0 = SPY) |
| **Correlation (r) / R²** | `0.64` / `41.19%` | - | Market correlation & % variance explained |
| **Annualized Jensen's Alpha (α)** | `-1.63%` | `t=-0.26 (p=0.793)` | True risk-adjusted alpha over CAPM |
| **Tracking Error** | `11.95%` | - | Annualized excess return volatility |
| **Up / Down Capture** | `33.47%` / `31.80%` | - | % of market up/down movements captured |

## 🔬 6. Statistical Significance & Hypothesis Testing

| Statistical Test | Result / Statistic | P-Value | Verdict (α = 0.05) |
| :--- | :--- | :--- | :--- |
| **Trade Return T-Test (H0: μ ≤ 0)** | `t = +1.182` | `p = 0.1193 (1-tail)` | ❌ Not Significant |
| **95% Confidence Interval for Mean** | `[-0.90%, +3.59%]` | - | Bounds for true average trade return |
| **Binomial Win Rate Test (H0: W ≤ 50%)** | `Wins: 85/204` | `p = 0.9930` | ❌ Not Significant vs Coin Flip |
| **Probabilistic Sharpe Ratio (PSR)** | `45.5%` | `Target SR > 0` | ⚠️ Low Confidence (< 95%) |
| **Min Track Record Length (MinTRL)** | `N/A` | `95% Conf.` | Required sample to prove skill |

## 📐 7. Optimal Position Sizing (Kelly Criterion)

- **Full Kelly Sizing ($K^*$)**: `+7.93%` (Maximum geometric growth)
- **Recommended Half-Kelly Sizing**: `+3.96%` (Institutional risk standard)
- **Current Configured Bet Size**: `2.0%`

> [!NOTE]
> **Conservative Sizing**: Current sizing (`2.0%`) is within safe risk bounds.

## 📋 8. Recent 10 Trades Audit

| # | Date | Ticker | Type | Status | Entry Price | Exit / Current | PnL % | Profit ($) | Equity |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 230 | 2026-12-31 | **MA** | LONG | `CLOSED` | $663.60 | $663.60 | +0.00% | $-0.21 | $10,339.99 |
| 232 | 2026-12-31 | **GM** | LONG | `CLOSED` | $90.31 | $90.31 | +0.00% | $-0.21 | $10,339.99 |
| 228 | 2026-12-31 | **SOFI** | LONG | `OPEN` | $12.65 | $12.65 | +0.00% | $-0.10 | $10,338.09 |
| 231 | 2026-12-31 | **NFLX** | LONG | `OPEN` | $62.34 | $62.34 | +0.00% | $-0.10 | $10,338.09 |
| 229 | 2026-12-31 | **DKNG** | LONG | `CLOSED` | $17.42 | $17.42 | +0.00% | $-0.21 | $10,339.99 |
| 236 | 2027-01-01 | **TGT** | SHORT | `OPEN` | $156.95 | $156.95 | +0.00% | $-0.10 | $10,338.09 |
| 233 | 2027-01-01 | **CVX** | SHORT | `OPEN` | $215.87 | $215.87 | +0.00% | $-0.10 | $10,338.09 |
| 234 | 2027-01-01 | **ORCL** | SHORT | `OPEN` | $111.04 | $111.04 | +0.00% | $-0.10 | $10,338.09 |
| 235 | 2027-01-01 | **ARM** | SHORT | `OPEN` | $171.56 | $171.56 | +0.00% | $-0.10 | $10,338.09 |
| 237 | 2027-01-01 | **DDOG** | SHORT | `OPEN` | $200.73 | $200.73 | +0.00% | $-0.10 | $10,338.09 |
