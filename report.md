# 🚀 Trading Strategy Quantitative Performance Report

> **Period**: `2025-12-25` to `2026-12-25` (365 days / 1.00 yrs) &nbsp;|&nbsp; **Initial Capital**: `$10,000.00` &nbsp;|&nbsp; **Position Sizing**: `2%` &nbsp;|&nbsp; **Benchmark**: `SPY`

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
- **Total Slippage**: `$29.11`
- **Total Borrow Costs**: `$72.98`

> [!WARNING]
> **Strategy Lagged Market**: The bot generated **+3.61%** vs SPY's **+8.41%** (Active lag: **$480.39**).

## 📊 1. Capital & Return Overview

| Metric | Your Bot | S&P 500 (SPY) | Active Spread / Advantage |
| :--- | :--- | :--- | :--- |
| **Ending Equity** | **$10,360.65** | $10,841.04 | **$-480.39** |
| **Net Profit** | **$+360.65** | $+841.04 | **$-480.39** |
| **Cumulative Return** | **+3.61%** | +8.41% | **-4.80%** |
| **CAGR (Annualized)** | **+3.61%** | +8.42% | **-4.81%** |
| **Peak Equity (HWM)** | $10,733.68 | - | - |

## 🎯 2. Trade Execution & Win/Loss Profile

- **Total Trades**: `158` (Closed: `139` | Open Mark-to-Market: `19`)
- **Long Trades**: `98` (Win Rate: `44.90%`) | **Short Trades**: `60` (Win Rate: `38.33%`)

| Trade Metric | Value | Metric | Value |
| :--- | :--- | :--- | :--- |
| **Winning Trades** | `67 (42.41%)` | **Losing Trades** | `77 (48.73%)` |
| **Average Trade Return** | `+1.85%` | **Median Trade Return** | `+0.00%` |
| **Average Win Return** | `+15.01%` | **Average Loss Return** | `-9.26%` |
| **Average Win ($)** | `$26.69` | **Average Loss ($)** | `$18.52` |
| **Payoff Ratio (W/L)** | `1.62x` | **Profit Factor** | `1.25` |
| **Expectancy (%)** | `+1.85%` | **Expectancy ($ / Trade)** | `$+2.29` |
| **Max Consec. Wins** | `8` | **Max Consec. Losses** | `8` |
| **Avg Holding Period** | `108.6 days` | **Trade Frequency** | `13.2/mo (158.1/yr)` |
| **Best Single Trade** | `AMD (+136.43%)` | **Worst Single Trade** | `SNOW (-53.17%)` |

## 🛡️ 3. Risk, Volatility & Tail Metrics

| Risk Metric | Your Bot | S&P 500 (SPY) | Description / Notes |
| :--- | :--- | :--- | :--- |
| **Annualized Volatility (σ)** | `7.48%` | `15.55%` | Total return dispersion |
| **Downside Deviation (σ_down)** | `5.35%` | - | Volatility of negative returns only |
| **Max Drawdown (MDD)** | `-5.78%` | `-11.62%` | Peak-to-trough worst drop |
| **Average Drawdown** | `-1.50%` | - | Mean depth during underwater periods |
| **Max Drawdown Duration** | `78 days` | - | Longest recovery period |
| **Historical VaR (95% / 99%)** | `-0.72%` / `-1.11%` | - | 1-in-20 / 1-in-100 day risk threshold |
| **Conditional VaR (CVaR 95%)** | `-1.01%` | - | Expected loss beyond 95% VaR |
| **Return Skewness / Kurtosis** | `2.83` / `17.96` | - | Right-tail upside vs heavy tail risk |

## ⚖️ 4. Risk-Adjusted Performance Ratios

| Ratio | Your Bot | S&P 500 (SPY) | Target / Guideline |
| :--- | :--- | :--- | :--- |
| **Sharpe Ratio (Annualized)** | **`-0.12`** | `0.25` | `> 1.0` Good, `> 2.0` Excellent |
| **Sortino Ratio (Downside)** | **`-0.17`** | - | `> 1.5` Good, `> 3.0` Excellent |
| **Calmar Ratio (CAGR / MDD)** | `0.62` | - | `> 1.0` Acceptable, `> 3.0` Great |
| **Sterling Ratio** | `2.41` | - | Return per average drawdown |
| **Omega Ratio (Threshold Rf)** | `0.98` | - | `> 1.0` denotes positive strategy edge |
| **Gain-to-Pain Ratio (Schwager)** | `0.09` | - | `> 1.0` Good, `> 2.0` Excellent |
| **Information Ratio (vs SPY)** | `-0.38` | - | `> 0.5` Good, `> 1.0` Elite |
| **Treynor Ratio (CAGR / Beta)** | `-0.03` | - | Excess return per unit of systematic risk |

## 📈 5. Benchmark (SPY) Factor Attribution

| CAPM / Factor Metric | Estimate | Test Stat / P-Value | Interpretation |
| :--- | :--- | :--- | :--- |
| **Beta (β to SPY)** | `0.29` | `SE=0.02 (p=0.000)` | Systematic sensitivity (1.0 = SPY) |
| **Correlation (r) / R²** | `0.60` / `36.29%` | - | Market correlation & % variance explained |
| **Annualized Jensen's Alpha (α)** | `-1.97%` | `t=-0.34 (p=0.736)` | True risk-adjusted alpha over CAPM |
| **Tracking Error** | `12.55%` | - | Annualized excess return volatility |
| **Up / Down Capture** | `27.97%` / `26.42%` | - | % of market up/down movements captured |

## 🔬 6. Statistical Significance & Hypothesis Testing

| Statistical Test | Result / Statistic | P-Value | Verdict (α = 0.05) |
| :--- | :--- | :--- | :--- |
| **Trade Return T-Test (H0: μ ≤ 0)** | `t = +1.269` | `p = 0.1032 (1-tail)` | ❌ Not Significant |
| **95% Confidence Interval for Mean** | `[-1.03%, +4.74%]` | - | Bounds for true average trade return |
| **Binomial Win Rate Test (H0: W ≤ 50%)** | `Wins: 67/158` | `p = 0.9768` | ❌ Not Significant vs Coin Flip |
| **Probabilistic Sharpe Ratio (PSR)** | `46.1%` | `Target SR > 0` | ⚠️ Low Confidence (< 95%) |
| **Min Track Record Length (MinTRL)** | `N/A` | `95% Conf.` | Required sample to prove skill |

## 📐 7. Optimal Position Sizing (Kelly Criterion)

- **Full Kelly Sizing ($K^*$)**: `+6.89%` (Maximum geometric growth)
- **Recommended Half-Kelly Sizing**: `+3.45%` (Institutional risk standard)
- **Current Configured Bet Size**: `2.0%`

> [!NOTE]
> **Conservative Sizing**: Current sizing (`2.0%`) is within safe risk bounds.

## 📋 8. Recent 10 Trades Audit

| # | Date | Ticker | Type | Status | Entry Price | Exit / Current | PnL % | Profit ($) | Equity |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 181 | 2026-12-24 | **TGT** | LONG | `OPEN` | $157.95 | $157.95 | +0.00% | $-0.10 | $10,360.65 |
| 177 | 2026-12-24 | **RIOT** | LONG | `CLOSED` | $17.63 | $17.63 | +0.00% | $-0.21 | $10,361.97 |
| 188 | 2026-12-25 | **LLY** | LONG | `OPEN` | $1349.81 | $1349.81 | +0.00% | $-0.10 | $10,360.65 |
| 182 | 2026-12-25 | **GME** | SHORT | `OPEN` | $22.22 | $22.22 | +0.00% | $-0.10 | $10,360.65 |
| 183 | 2026-12-25 | **TSLA** | LONG | `OPEN` | $393.52 | $393.52 | +0.00% | $-0.10 | $10,360.65 |
| 184 | 2026-12-25 | **JPM** | LONG | `OPEN` | $311.50 | $311.50 | +0.00% | $-0.10 | $10,360.65 |
| 185 | 2026-12-25 | **GS** | LONG | `OPEN` | $819.19 | $819.19 | +0.00% | $-0.10 | $10,360.65 |
| 186 | 2026-12-25 | **LOW** | LONG | `OPEN` | $219.40 | $219.40 | +0.00% | $-0.10 | $10,360.65 |
| 187 | 2026-12-25 | **F** | LONG | `OPEN` | $12.75 | $12.75 | +0.00% | $-0.10 | $10,360.65 |
| 189 | 2026-12-25 | **BABA** | LONG | `OPEN` | $85.29 | $85.29 | +0.00% | $-0.10 | $10,360.65 |
