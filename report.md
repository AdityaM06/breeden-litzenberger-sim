# 🚀 Trading Strategy Quantitative Performance Report

> **Period**: `2025-12-25` to `2026-12-31` (371 days / 1.02 yrs) &nbsp;|&nbsp; **Initial Capital**: `$10,000.00` &nbsp;|&nbsp; **Position Sizing**: `2%` &nbsp;|&nbsp; **Benchmark**: `SPY`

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
- **Skipped Trades**: `34`
- **Estimated Exit Dates**: `95` (closed trades logged without one)
- **Total Commissions**: `$0.00`
- **Total Slippage**: `$37.06`
- **Total Borrow Costs**: `$72.50`

> [!WARNING]
> **Strategy Lagged Market**: The bot generated **+2.94%** vs SPY's **+5.95%** (Active lag: **$300.60**).

## 📊 1. Capital & Return Overview

| Metric | Your Bot | S&P 500 (SPY) | Active Spread / Advantage |
| :--- | :--- | :--- | :--- |
| **Ending Equity** | **$10,294.10** | $10,594.70 | **$-300.60** |
| **Net Profit** | **$+294.10** | $+594.70 | **$-300.60** |
| **Cumulative Return** | **+2.94%** | +5.95% | **-3.01%** |
| **CAGR (Annualized)** | **+2.89%** | +5.85% | **-2.96%** |
| **Peak Equity (HWM)** | $10,867.30 | - | - |

## 🎯 2. Trade Execution & Win/Loss Profile

- **Total Trades**: `198` (Closed: `177` | Open Mark-to-Market: `21`)
- **Long Trades**: `138` (Win Rate: `38.41%`) | **Short Trades**: `60` (Win Rate: `48.33%`)

| Trade Metric | Value | Metric | Value |
| :--- | :--- | :--- | :--- |
| **Winning Trades** | `82 (41.41%)` | **Losing Trades** | `109 (55.05%)` |
| **Average Trade Return** | `+1.38%` | **Median Trade Return** | `-0.43%` |
| **Average Win Return** | `+12.33%` | **Average Loss Return** | `-6.77%` |
| **Average Win ($)** | `$22.00` | **Average Loss ($)** | `$13.84` |
| **Payoff Ratio (W/L)** | `1.82x` | **Profit Factor** | `1.20` |
| **Expectancy (%)** | `+1.38%` | **Expectancy ($ / Trade)** | `$+1.49` |
| **Max Consec. Wins** | `8` | **Max Consec. Losses** | `8` |
| **Avg Holding Period** | `87.4 days` | **Trade Frequency** | `16.2/mo (194.9/yr)` |
| **Best Single Trade** | `AMD (+136.43%)` | **Worst Single Trade** | `SNOW (-53.17%)` |

## 🛡️ 3. Risk, Volatility & Tail Metrics

| Risk Metric | Your Bot | S&P 500 (SPY) | Description / Notes |
| :--- | :--- | :--- | :--- |
| **Annualized Volatility (σ)** | `8.82%` | `15.48%` | Total return dispersion |
| **Downside Deviation (σ_down)** | `6.37%` | - | Volatility of negative returns only |
| **Max Drawdown (MDD)** | `-7.55%` | `-11.62%` | Peak-to-trough worst drop |
| **Average Drawdown** | `-1.74%` | - | Mean depth during underwater periods |
| **Max Drawdown Duration** | `70 days` | - | Longest recovery period |
| **Historical VaR (95% / 99%)** | `-0.91%` / `-1.33%` | - | 1-in-20 / 1-in-100 day risk threshold |
| **Conditional VaR (CVaR 95%)** | `-1.24%` | - | Expected loss beyond 95% VaR |
| **Return Skewness / Kurtosis** | `3.41` / `24.51` | - | Right-tail upside vs heavy tail risk |

## ⚖️ 4. Risk-Adjusted Performance Ratios

| Ratio | Your Bot | S&P 500 (SPY) | Target / Guideline |
| :--- | :--- | :--- | :--- |
| **Sharpe Ratio (Annualized)** | **`-0.18`** | `0.09` | `> 1.0` Good, `> 2.0` Excellent |
| **Sortino Ratio (Downside)** | **`-0.25`** | - | `> 1.5` Good, `> 3.0` Excellent |
| **Calmar Ratio (CAGR / MDD)** | `0.38` | - | `> 1.0` Acceptable, `> 3.0` Great |
| **Sterling Ratio** | `1.66` | - | Return per average drawdown |
| **Omega Ratio (Threshold Rf)** | `0.98` | - | `> 1.0` denotes positive strategy edge |
| **Gain-to-Pain Ratio (Schwager)** | `0.06` | - | `> 1.0` Good, `> 2.0` Excellent |
| **Information Ratio (vs SPY)** | `-0.26` | - | `> 0.5` Good, `> 1.0` Elite |
| **Treynor Ratio (CAGR / Beta)** | `-0.04` | - | Excess return per unit of systematic risk |

## 📈 5. Benchmark (SPY) Factor Attribution

| CAPM / Factor Metric | Estimate | Test Stat / P-Value | Interpretation |
| :--- | :--- | :--- | :--- |
| **Beta (β to SPY)** | `0.39` | `SE=0.03 (p=0.000)` | Systematic sensitivity (1.0 = SPY) |
| **Correlation (r) / R²** | `0.69` / `46.95%` | - | Market correlation & % variance explained |
| **Annualized Jensen's Alpha (α)** | `-2.08%` | `t=-0.33 (p=0.738)` | True risk-adjusted alpha over CAPM |
| **Tracking Error** | `11.42%` | - | Annualized excess return volatility |
| **Up / Down Capture** | `37.09%` / `36.17%` | - | % of market up/down movements captured |

## 🔬 6. Statistical Significance & Hypothesis Testing

| Statistical Test | Result / Statistic | P-Value | Verdict (α = 0.05) |
| :--- | :--- | :--- | :--- |
| **Trade Return T-Test (H0: μ ≤ 0)** | `t = +1.196` | `p = 0.1165 (1-tail)` | ❌ Not Significant |
| **95% Confidence Interval for Mean** | `[-0.90%, +3.66%]` | - | Bounds for true average trade return |
| **Binomial Win Rate Test (H0: W ≤ 50%)** | `Wins: 82/198` | `p = 0.9937` | ❌ Not Significant vs Coin Flip |
| **Probabilistic Sharpe Ratio (PSR)** | `44.1%` | `Target SR > 0` | ⚠️ Low Confidence (< 95%) |
| **Min Track Record Length (MinTRL)** | `N/A` | `95% Conf.` | Required sample to prove skill |

## 📐 7. Optimal Position Sizing (Kelly Criterion)

- **Full Kelly Sizing ($K^*$)**: `+9.25%` (Maximum geometric growth)
- **Recommended Half-Kelly Sizing**: `+4.63%` (Institutional risk standard)
- **Current Configured Bet Size**: `2.0%`

> [!NOTE]
> **Conservative Sizing**: Current sizing (`2.0%`) is within safe risk bounds.

## 📋 8. Recent 10 Trades Audit

| # | Date | Ticker | Type | Status | Entry Price | Exit / Current | PnL % | Profit ($) | Equity |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 221 | 2026-12-30 | **PG** | LONG | `CLOSED` | $173.85 | $172.63 | -0.70% | $-1.66 | $10,320.61 |
| 222 | 2026-12-30 | **PEP** | LONG | `CLOSED` | $138.78 | $139.26 | +0.35% | $+0.51 | $10,320.61 |
| 224 | 2026-12-30 | **TGT** | LONG | `CLOSED` | $158.41 | $156.95 | -0.92% | $-2.11 | $10,320.61 |
| 226 | 2026-12-30 | **BAC** | LONG | `CLOSED` | $46.70 | $46.49 | -0.45% | $-1.13 | $10,320.61 |
| 220 | 2026-12-30 | **DIS** | LONG | `CLOSED` | $134.86 | $133.12 | -1.29% | $-2.87 | $10,320.61 |
| 231 | 2026-12-31 | **MA** | LONG | `OPEN` | $663.60 | $663.60 | +0.00% | $-0.10 | $10,294.10 |
| 228 | 2026-12-31 | **GM** | LONG | `OPEN` | $90.31 | $90.31 | +0.00% | $-0.10 | $10,294.10 |
| 229 | 2026-12-31 | **DKNG** | LONG | `OPEN` | $17.42 | $17.42 | +0.00% | $-0.10 | $10,294.10 |
| 230 | 2026-12-31 | **NFLX** | LONG | `OPEN` | $62.34 | $62.34 | +0.00% | $-0.10 | $10,294.10 |
| 232 | 2026-12-31 | **SOFI** | LONG | `OPEN` | $12.65 | $12.65 | +0.00% | $-0.10 | $10,294.10 |
