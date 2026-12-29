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
- **Skipped Trades**: `31`
- **Estimated Exit Dates**: `95` (closed trades logged without one)
- **Total Commissions**: `$0.00`
- **Total Slippage**: `$32.60`
- **Total Borrow Costs**: `$81.08`

> [!WARNING]
> **Strategy Lagged Market**: The bot generated **+2.32%** vs SPY's **+7.83%** (Active lag: **$551.00**).

## 📊 1. Capital & Return Overview

| Metric | Your Bot | S&P 500 (SPY) | Active Spread / Advantage |
| :--- | :--- | :--- | :--- |
| **Ending Equity** | **$10,232.04** | $10,783.05 | **$-551.00** |
| **Net Profit** | **$+232.04** | $+783.05 | **$-551.00** |
| **Cumulative Return** | **+2.32%** | +7.83% | **-5.51%** |
| **CAGR (Annualized)** | **+2.30%** | +7.75% | **-5.45%** |
| **Peak Equity (HWM)** | $10,637.70 | - | - |

## 🎯 2. Trade Execution & Win/Loss Profile

- **Total Trades**: `180` (Closed: `155` | Open Mark-to-Market: `25`)
- **Long Trades**: `117` (Win Rate: `41.88%`) | **Short Trades**: `63` (Win Rate: `47.62%`)

| Trade Metric | Value | Metric | Value |
| :--- | :--- | :--- | :--- |
| **Winning Trades** | `79 (43.89%)` | **Losing Trades** | `87 (48.33%)` |
| **Average Trade Return** | `+1.05%` | **Median Trade Return** | `+0.00%` |
| **Average Win Return** | `+11.87%` | **Average Loss Return** | `-8.59%` |
| **Average Win ($)** | `$22.30` | **Average Loss ($)** | `$17.56` |
| **Payoff Ratio (W/L)** | `1.38x` | **Profit Factor** | `1.15` |
| **Expectancy (%)** | `+1.05%` | **Expectancy ($ / Trade)** | `$+1.30` |
| **Max Consec. Wins** | `6` | **Max Consec. Losses** | `7` |
| **Avg Holding Period** | `94.3 days` | **Trade Frequency** | `14.8/mo (178.2/yr)` |
| **Best Single Trade** | `AMD (+136.43%)` | **Worst Single Trade** | `SNOW (-53.17%)` |

## 🛡️ 3. Risk, Volatility & Tail Metrics

| Risk Metric | Your Bot | S&P 500 (SPY) | Description / Notes |
| :--- | :--- | :--- | :--- |
| **Annualized Volatility (σ)** | `7.11%` | `15.49%` | Total return dispersion |
| **Downside Deviation (σ_down)** | `5.20%` | - | Volatility of negative returns only |
| **Max Drawdown (MDD)** | `-6.37%` | `-11.62%` | Peak-to-trough worst drop |
| **Average Drawdown** | `-1.58%` | - | Mean depth during underwater periods |
| **Max Drawdown Duration** | `65 days` | - | Longest recovery period |
| **Historical VaR (95% / 99%)** | `-0.72%` / `-1.11%` | - | 1-in-20 / 1-in-100 day risk threshold |
| **Conditional VaR (CVaR 95%)** | `-0.98%` | - | Expected loss beyond 95% VaR |
| **Return Skewness / Kurtosis** | `3.20` / `24.07` | - | Right-tail upside vs heavy tail risk |

## ⚖️ 4. Risk-Adjusted Performance Ratios

| Ratio | Your Bot | S&P 500 (SPY) | Target / Guideline |
| :--- | :--- | :--- | :--- |
| **Sharpe Ratio (Annualized)** | **`-0.31`** | `0.21` | `> 1.0` Good, `> 2.0` Excellent |
| **Sortino Ratio (Downside)** | **`-0.42`** | - | `> 1.5` Good, `> 3.0` Excellent |
| **Calmar Ratio (CAGR / MDD)** | `0.36` | - | `> 1.0` Acceptable, `> 3.0` Great |
| **Sterling Ratio** | `1.45` | - | Return per average drawdown |
| **Omega Ratio (Threshold Rf)** | `0.96` | - | `> 1.0` denotes positive strategy edge |
| **Gain-to-Pain Ratio (Schwager)** | `0.06` | - | `> 1.0` Good, `> 2.0` Excellent |
| **Information Ratio (vs SPY)** | `-0.42` | - | `> 0.5` Good, `> 1.0` Elite |
| **Treynor Ratio (CAGR / Beta)** | `-0.09` | - | Excess return per unit of systematic risk |

## 📈 5. Benchmark (SPY) Factor Attribution

| CAPM / Factor Metric | Estimate | Test Stat / P-Value | Interpretation |
| :--- | :--- | :--- | :--- |
| **Beta (β to SPY)** | `0.25` | `SE=0.02 (p=0.000)` | Systematic sensitivity (1.0 = SPY) |
| **Correlation (r) / R²** | `0.54` / `29.38%` | - | Market correlation & % variance explained |
| **Annualized Jensen's Alpha (α)** | `-2.87%` | `t=-0.49 (p=0.621)` | True risk-adjusted alpha over CAPM |
| **Tracking Error** | `13.08%` | - | Annualized excess return volatility |
| **Up / Down Capture** | `22.09%` / `21.25%` | - | % of market up/down movements captured |

## 🔬 6. Statistical Significance & Hypothesis Testing

| Statistical Test | Result / Statistic | P-Value | Verdict (α = 0.05) |
| :--- | :--- | :--- | :--- |
| **Trade Return T-Test (H0: μ ≤ 0)** | `t = +0.852` | `p = 0.1978 (1-tail)` | ❌ Not Significant |
| **95% Confidence Interval for Mean** | `[-1.39%, +3.50%]` | - | Bounds for true average trade return |
| **Binomial Win Rate Test (H0: W ≤ 50%)** | `Wins: 79/180` | `p = 0.9569` | ❌ Not Significant vs Coin Flip |
| **Probabilistic Sharpe Ratio (PSR)** | `38.9%` | `Target SR > 0` | ⚠️ Low Confidence (< 95%) |
| **Min Track Record Length (MinTRL)** | `N/A` | `95% Conf.` | Required sample to prove skill |

## 📐 7. Optimal Position Sizing (Kelly Criterion)

- **Full Kelly Sizing ($K^*$)**: `+3.25%` (Maximum geometric growth)
- **Recommended Half-Kelly Sizing**: `+1.63%` (Institutional risk standard)
- **Current Configured Bet Size**: `2.0%`

> [!NOTE]
> **Conservative Sizing**: Current sizing (`2.0%`) is within safe risk bounds.

## 📋 8. Recent 10 Trades Audit

| # | Date | Ticker | Type | Status | Entry Price | Exit / Current | PnL % | Profit ($) | Equity |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 193 | 2026-12-29 | **LMT** | LONG | `OPEN` | $627.32 | $627.32 | +0.00% | $-0.10 | $10,232.04 |
| 192 | 2026-12-29 | **UBER** | LONG | `OPEN` | $58.86 | $58.86 | +0.00% | $-0.10 | $10,232.04 |
| 191 | 2026-12-29 | **SOFI** | LONG | `OPEN` | $12.78 | $12.78 | +0.00% | $-0.10 | $10,232.04 |
| 210 | 2026-12-29 | **JD** | LONG | `OPEN` | $27.42 | $26.68 | -2.68% | $-5.59 | $10,232.04 |
| 206 | 2026-12-29 | **MCD** | LONG | `CLOSED` | $287.81 | $290.14 | +0.81% | $+1.45 | $10,234.29 |
| 205 | 2026-12-29 | **CMG** | LONG | `CLOSED` | $36.84 | $37.26 | +1.14% | $+2.13 | $10,234.29 |
| 204 | 2026-12-29 | **PG** | LONG | `CLOSED` | $175.35 | $175.31 | -0.02% | $-0.25 | $10,234.29 |
| 203 | 2026-12-29 | **DIS** | LONG | `CLOSED` | $135.30 | $135.50 | +0.15% | $+0.10 | $10,234.29 |
| 195 | 2026-12-29 | **CAT** | LONG | `OPEN` | $584.00 | $584.00 | +0.00% | $-0.10 | $10,232.04 |
| 211 | 2026-12-29 | **AA** | LONG | `OPEN` | $35.71 | $35.71 | +0.00% | $-0.10 | $10,232.04 |
