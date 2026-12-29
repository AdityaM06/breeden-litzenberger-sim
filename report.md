# 🚀 Trading Strategy Quantitative Performance Report

> **Period**: `2025-12-25` to `2026-12-29` (369 days / 1.01 yrs) &nbsp;|&nbsp; **Initial Capital**: `$10,000.00` &nbsp;|&nbsp; **Position Sizing**: `2%` &nbsp;|&nbsp; **Benchmark**: `SPY`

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
- **Skipped Trades**: `30`
- **Estimated Exit Dates**: `95` (closed trades logged without one)
- **Total Commissions**: `$0.00`
- **Total Slippage**: `$30.94`
- **Total Borrow Costs**: `$82.07`

> [!WARNING]
> **Strategy Lagged Market**: The bot generated **+2.09%** vs SPY's **+8.17%** (Active lag: **$608.21**).

## 📊 1. Capital & Return Overview

| Metric | Your Bot | S&P 500 (SPY) | Active Spread / Advantage |
| :--- | :--- | :--- | :--- |
| **Ending Equity** | **$10,208.67** | $10,816.88 | **$-608.21** |
| **Net Profit** | **$+208.67** | $+816.88 | **$-608.21** |
| **Cumulative Return** | **+2.09%** | +8.17% | **-6.08%** |
| **CAGR (Annualized)** | **+2.07%** | +8.08% | **-6.02%** |
| **Peak Equity (HWM)** | $10,610.17 | - | - |

## 🎯 2. Trade Execution & Win/Loss Profile

- **Total Trades**: `169` (Closed: `150` | Open Mark-to-Market: `19`)
- **Long Trades**: `108` (Win Rate: `43.52%`) | **Short Trades**: `61` (Win Rate: `42.62%`)

| Trade Metric | Value | Metric | Value |
| :--- | :--- | :--- | :--- |
| **Winning Trades** | `73 (43.20%)` | **Losing Trades** | `85 (50.30%)` |
| **Average Trade Return** | `+0.98%` | **Median Trade Return** | `-0.03%` |
| **Average Win Return** | `+12.75%` | **Average Loss Return** | `-9.00%` |
| **Average Win ($)** | `$23.94` | **Average Loss ($)** | `$18.09` |
| **Payoff Ratio (W/L)** | `1.42x` | **Profit Factor** | `1.14` |
| **Expectancy (%)** | `+0.98%` | **Expectancy ($ / Trade)** | `$+1.24` |
| **Max Consec. Wins** | `5` | **Max Consec. Losses** | `10` |
| **Avg Holding Period** | `100.9 days` | **Trade Frequency** | `13.9/mo (167.3/yr)` |
| **Best Single Trade** | `AMD (+136.43%)` | **Worst Single Trade** | `SNOW (-53.17%)` |

## 🛡️ 3. Risk, Volatility & Tail Metrics

| Risk Metric | Your Bot | S&P 500 (SPY) | Description / Notes |
| :--- | :--- | :--- | :--- |
| **Annualized Volatility (σ)** | `7.04%` | `15.49%` | Total return dispersion |
| **Downside Deviation (σ_down)** | `5.15%` | - | Volatility of negative returns only |
| **Max Drawdown (MDD)** | `-6.18%` | `-11.62%` | Peak-to-trough worst drop |
| **Average Drawdown** | `-1.59%` | - | Mean depth during underwater periods |
| **Max Drawdown Duration** | `65 days` | - | Longest recovery period |
| **Historical VaR (95% / 99%)** | `-0.73%` / `-1.11%` | - | 1-in-20 / 1-in-100 day risk threshold |
| **Conditional VaR (CVaR 95%)** | `-0.96%` | - | Expected loss beyond 95% VaR |
| **Return Skewness / Kurtosis** | `3.07` / `22.17` | - | Right-tail upside vs heavy tail risk |

## ⚖️ 4. Risk-Adjusted Performance Ratios

| Ratio | Your Bot | S&P 500 (SPY) | Target / Guideline |
| :--- | :--- | :--- | :--- |
| **Sharpe Ratio (Annualized)** | **`-0.35`** | `0.23` | `> 1.0` Good, `> 2.0` Excellent |
| **Sortino Ratio (Downside)** | **`-0.47`** | - | `> 1.5` Good, `> 3.0` Excellent |
| **Calmar Ratio (CAGR / MDD)** | `0.33` | - | `> 1.0` Acceptable, `> 3.0` Great |
| **Sterling Ratio** | `1.30` | - | Return per average drawdown |
| **Omega Ratio (Threshold Rf)** | `0.95` | - | `> 1.0` denotes positive strategy edge |
| **Gain-to-Pain Ratio (Schwager)** | `0.05` | - | `> 1.0` Good, `> 2.0` Excellent |
| **Information Ratio (vs SPY)** | `-0.45` | - | `> 0.5` Good, `> 1.0` Elite |
| **Treynor Ratio (CAGR / Beta)** | `-0.10` | - | Excess return per unit of systematic risk |

## 📈 5. Benchmark (SPY) Factor Attribution

| CAPM / Factor Metric | Estimate | Test Stat / P-Value | Interpretation |
| :--- | :--- | :--- | :--- |
| **Beta (β to SPY)** | `0.24` | `SE=0.02 (p=0.000)` | Systematic sensitivity (1.0 = SPY) |
| **Correlation (r) / R²** | `0.52` / `27.53%` | - | Market correlation & % variance explained |
| **Annualized Jensen's Alpha (α)** | `-3.11%` | `t=-0.54 (p=0.592)` | True risk-adjusted alpha over CAPM |
| **Tracking Error** | `13.23%` | - | Annualized excess return volatility |
| **Up / Down Capture** | `21.16%` / `20.55%` | - | % of market up/down movements captured |

## 🔬 6. Statistical Significance & Hypothesis Testing

| Statistical Test | Result / Statistic | P-Value | Verdict (α = 0.05) |
| :--- | :--- | :--- | :--- |
| **Trade Return T-Test (H0: μ ≤ 0)** | `t = +0.744` | `p = 0.2288 (1-tail)` | ❌ Not Significant |
| **95% Confidence Interval for Mean** | `[-1.63%, +3.60%]` | - | Bounds for true average trade return |
| **Binomial Win Rate Test (H0: W ≤ 50%)** | `Wins: 73/169` | `p = 0.9677` | ❌ Not Significant vs Coin Flip |
| **Probabilistic Sharpe Ratio (PSR)** | `37.5%` | `Target SR > 0` | ⚠️ Low Confidence (< 95%) |
| **Min Track Record Length (MinTRL)** | `N/A` | `95% Conf.` | Required sample to prove skill |

## 📐 7. Optimal Position Sizing (Kelly Criterion)

- **Full Kelly Sizing ($K^*$)**: `+3.13%` (Maximum geometric growth)
- **Recommended Half-Kelly Sizing**: `+1.57%` (Institutional risk standard)
- **Current Configured Bet Size**: `2.0%`

> [!NOTE]
> **Conservative Sizing**: Current sizing (`2.0%`) is within safe risk bounds.

## 📋 8. Recent 10 Trades Audit

| # | Date | Ticker | Type | Status | Entry Price | Exit / Current | PnL % | Profit ($) | Equity |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 190 | 2026-12-29 | **RTX** | LONG | `OPEN` | $210.25 | $210.25 | +0.00% | $-0.10 | $10,208.67 |
| 191 | 2026-12-29 | **ORCL** | SHORT | `OPEN` | $117.71 | $117.71 | +0.00% | $-0.10 | $10,208.67 |
| 192 | 2026-12-29 | **XLK** | LONG | `OPEN` | $167.34 | $167.34 | +0.00% | $-0.10 | $10,208.67 |
| 193 | 2026-12-29 | **PYPL** | LONG | `OPEN` | $56.81 | $56.81 | +0.00% | $-0.10 | $10,208.67 |
| 194 | 2026-12-29 | **MCD** | LONG | `OPEN` | $287.81 | $287.81 | +0.00% | $-0.10 | $10,208.67 |
| 195 | 2026-12-29 | **CMG** | LONG | `OPEN` | $36.84 | $36.84 | +0.00% | $-0.10 | $10,208.67 |
| 196 | 2026-12-29 | **PG** | LONG | `OPEN` | $175.35 | $175.35 | +0.00% | $-0.10 | $10,208.67 |
| 197 | 2026-12-29 | **DIS** | LONG | `OPEN` | $135.30 | $135.30 | +0.00% | $-0.10 | $10,208.67 |
| 198 | 2026-12-29 | **OXY** | LONG | `OPEN` | $53.06 | $53.06 | +0.00% | $-0.10 | $10,208.67 |
| 199 | 2026-12-29 | **JD** | LONG | `OPEN` | $27.42 | $27.42 | +0.00% | $-0.10 | $10,208.67 |
