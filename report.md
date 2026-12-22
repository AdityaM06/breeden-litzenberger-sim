# 🚀 Trading Strategy Quantitative Performance Report

> **Period**: `2025-12-25` to `2026-12-22` (362 days / 0.99 yrs) &nbsp;|&nbsp; **Initial Capital**: `$10,000.00` &nbsp;|&nbsp; **Position Sizing**: `2%` &nbsp;|&nbsp; **Benchmark**: `SPY`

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
- **Total Slippage**: `$27.24`
- **Total Borrow Costs**: `$72.25`

> [!WARNING]
> **Strategy Lagged Market**: The bot generated **+0.91%** vs SPY's **+6.51%** (Active lag: **$560.53**).

## 📊 1. Capital & Return Overview

| Metric | Your Bot | S&P 500 (SPY) | Active Spread / Advantage |
| :--- | :--- | :--- | :--- |
| **Ending Equity** | **$10,090.56** | $10,651.09 | **$-560.53** |
| **Net Profit** | **$+90.56** | $+651.09 | **$-560.53** |
| **Cumulative Return** | **+0.91%** | +6.51% | **-5.61%** |
| **CAGR (Annualized)** | **+0.91%** | +6.57% | **-5.66%** |
| **Peak Equity (HWM)** | $10,500.60 | - | - |

## 🎯 2. Trade Execution & Win/Loss Profile

- **Total Trades**: `145` (Closed: `134` | Open Mark-to-Market: `11`)
- **Long Trades**: `93` (Win Rate: `44.09%`) | **Short Trades**: `52` (Win Rate: `38.46%`)

| Trade Metric | Value | Metric | Value |
| :--- | :--- | :--- | :--- |
| **Winning Trades** | `61 (42.07%)` | **Losing Trades** | `82 (56.55%)` |
| **Average Trade Return** | `+0.62%` | **Median Trade Return** | `-3.54%` |
| **Average Win Return** | `+14.60%` | **Average Loss Return** | `-9.77%` |
| **Average Win ($)** | `$27.95` | **Average Loss ($)** | `$19.69` |
| **Payoff Ratio (W/L)** | `1.49x` | **Profit Factor** | `1.06` |
| **Expectancy (%)** | `+0.62%` | **Expectancy ($ / Trade)** | `$+0.63` |
| **Max Consec. Wins** | `6` | **Max Consec. Losses** | `8` |
| **Avg Holding Period** | `118.7 days` | **Trade Frequency** | `12.2/mo (146.3/yr)` |
| **Best Single Trade** | `AMD (+136.43%)` | **Worst Single Trade** | `SNOW (-53.17%)` |

## 🛡️ 3. Risk, Volatility & Tail Metrics

| Risk Metric | Your Bot | S&P 500 (SPY) | Description / Notes |
| :--- | :--- | :--- | :--- |
| **Annualized Volatility (σ)** | `7.84%` | `15.61%` | Total return dispersion |
| **Downside Deviation (σ_down)** | `5.65%` | - | Volatility of negative returns only |
| **Max Drawdown (MDD)** | `-6.37%` | `-11.62%` | Peak-to-trough worst drop |
| **Average Drawdown** | `-1.69%` | - | Mean depth during underwater periods |
| **Max Drawdown Duration** | `124 days` | - | Longest recovery period |
| **Historical VaR (95% / 99%)** | `-0.78%` / `-1.14%` | - | 1-in-20 / 1-in-100 day risk threshold |
| **Conditional VaR (CVaR 95%)** | `-1.09%` | - | Expected loss beyond 95% VaR |
| **Return Skewness / Kurtosis** | `2.88` / `19.07` | - | Right-tail upside vs heavy tail risk |

## ⚖️ 4. Risk-Adjusted Performance Ratios

| Ratio | Your Bot | S&P 500 (SPY) | Target / Guideline |
| :--- | :--- | :--- | :--- |
| **Sharpe Ratio (Annualized)** | **`-0.46`** | `0.13` | `> 1.0` Good, `> 2.0` Excellent |
| **Sortino Ratio (Downside)** | **`-0.63`** | - | `> 1.5` Good, `> 3.0` Excellent |
| **Calmar Ratio (CAGR / MDD)** | `0.14` | - | `> 1.0` Acceptable, `> 3.0` Great |
| **Sterling Ratio** | `0.54` | - | Return per average drawdown |
| **Omega Ratio (Threshold Rf)** | `0.93` | - | `> 1.0` denotes positive strategy edge |
| **Gain-to-Pain Ratio (Schwager)** | `0.03` | - | `> 1.0` Good, `> 2.0` Excellent |
| **Information Ratio (vs SPY)** | `-0.49` | - | `> 0.5` Good, `> 1.0` Elite |
| **Treynor Ratio (CAGR / Beta)** | `-0.10` | - | Excess return per unit of systematic risk |

## 📈 5. Benchmark (SPY) Factor Attribution

| CAPM / Factor Metric | Estimate | Test Stat / P-Value | Interpretation |
| :--- | :--- | :--- | :--- |
| **Beta (β to SPY)** | `0.35` | `SE=0.02 (p=0.000)` | Systematic sensitivity (1.0 = SPY) |
| **Correlation (r) / R²** | `0.70` / `49.49%` | - | Market correlation & % variance explained |
| **Annualized Jensen's Alpha (α)** | `-4.13%` | `t=-0.76 (p=0.445)` | True risk-adjusted alpha over CAPM |
| **Tracking Error** | `11.53%` | - | Annualized excess return volatility |
| **Up / Down Capture** | `33.18%` / `34.61%` | - | % of market up/down movements captured |

## 🔬 6. Statistical Significance & Hypothesis Testing

| Statistical Test | Result / Statistic | P-Value | Verdict (α = 0.05) |
| :--- | :--- | :--- | :--- |
| **Trade Return T-Test (H0: μ ≤ 0)** | `t = +0.401` | `p = 0.3443 (1-tail)` | ❌ Not Significant |
| **95% Confidence Interval for Mean** | `[-2.42%, +3.65%]` | - | Bounds for true average trade return |
| **Binomial Win Rate Test (H0: W ≤ 50%)** | `Wins: 61/145` | `p = 0.9771` | ❌ Not Significant vs Coin Flip |
| **Probabilistic Sharpe Ratio (PSR)** | `34.2%` | `Target SR > 0` | ⚠️ Low Confidence (< 95%) |
| **Min Track Record Length (MinTRL)** | `N/A` | `95% Conf.` | Required sample to prove skill |

## 📐 7. Optimal Position Sizing (Kelly Criterion)

- **Full Kelly Sizing ($K^*$)**: `+3.30%` (Maximum geometric growth)
- **Recommended Half-Kelly Sizing**: `+1.65%` (Institutional risk standard)
- **Current Configured Bet Size**: `2.0%`

> [!NOTE]
> **Conservative Sizing**: Current sizing (`2.0%`) is within safe risk bounds.

## 📋 8. Recent 10 Trades Audit

| # | Date | Ticker | Type | Status | Entry Price | Exit / Current | PnL % | Profit ($) | Equity |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 155 | 2026-08-13 | **UPS** | SHORT | `CLOSED` | $105.54 | $113.11 | -7.17% | $-17.45 | $10,101.78 |
| 154 | 2026-08-13 | **ABBV** | LONG | `CLOSED` | $250.82 | $288.99 | +15.22% | $+31.61 | $10,101.78 |
| 153 | 2026-08-13 | **SNOW** | LONG | `CLOSED` | $337.38 | $292.82 | -13.21% | $-27.82 | $10,101.78 |
| 152 | 2026-08-13 | **DDOG** | LONG | `CLOSED` | $252.24 | $195.30 | -22.57% | $-47.41 | $10,101.78 |
| 160 | 2026-08-13 | **DIA** | LONG | `CLOSED` | $537.91 | $496.65 | -7.67% | $-16.25 | $10,101.78 |
| 167 | 2026-12-22 | **F** | LONG | `OPEN` | $12.54 | $12.55 | +0.04% | $-0.02 | $10,090.56 |
| 164 | 2026-12-22 | **PLTR** | LONG | `OPEN` | $203.92 | $203.98 | +0.03% | $-0.04 | $10,090.56 |
| 165 | 2026-12-22 | **DKNG** | LONG | `OPEN` | $17.08 | $17.08 | +0.03% | $-0.04 | $10,090.56 |
| 166 | 2026-12-22 | **BAC** | LONG | `OPEN` | $46.42 | $46.44 | +0.04% | $-0.03 | $10,090.56 |
| 168 | 2026-12-22 | **AMC** | SHORT | `OPEN` | $3.62 | $3.62 | +0.00% | $-0.10 | $10,090.56 |
