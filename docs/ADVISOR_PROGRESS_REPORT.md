# Research Progress Report — Initial Empirical Implementation

**University:** Debre Berhan University  
**Department:** Data Science  
**Research title:** A Comparative Evaluation of Statistical Time-Series and Machine-Learning Models for Forecasting Trading Volume and Daily Return Volatility: Evidence from Five U.S.-Listed Technology Companies (2016–2026).

## Research group
- Surafel Arega — 1601636
- Eyob Mulugeta — 1601162
- Abebech Asnake — 1601465

## 1. Study design and data
The study examines Apple (AAPL), Amazon (AMZN), Alphabet (GOOGL), Microsoft (MSFT), and NVIDIA (NVDA). The supplied daily OHLCV data were downloaded from [Stooq's historical data database](https://stooq.com/db/h/). The supplied snapshot covers 2016-01-04 through 2026-10-30 and contains 2,723 observations per ticker (13,615 company-day records total).

The initial audit reported no duplicate ticker-date records, missing required OHLCV cells, non-positive OHLCV values, high-below-low violations, or OHLC consistency violations. All five ticker files shared the same observed trading dates. These counts and audit findings should be regenerated against the exact local data snapshot before final submission.

**Data limitation:** The source files do not contain Adjusted Close. Returns are calculated from Close and are not dividend-adjusted total returns. Corporate actions may affect the return series.

## 2. Preprocessing and feature engineering
The pipeline standardizes column names and types, orders records by ticker/date, creates a combined long-format dataset, and calculates close-to-close log returns, absolute returns, squared returns, log-transformed volume, and the daily high-low range ratio.

Next-session targets are aligned with lagged and rolling predictors using information available at the forecast origin. Features include lagged volume, absolute returns, squared returns, daily range, and rolling means over 5-, 10-, and 20-session windows.

## 3. Exploratory analysis
The EDA includes descriptive statistics, daily-return distributions, indexed closing-price comparisons, log-volume histories, annualized rolling 20-session volatility, pairwise daily-return correlations, and descriptive ADF diagnostics for log volume.

In the supplied sample, NVIDIA had the highest daily-return standard deviation (approximately 3.07%) and highest mean annualized 20-session rolling volatility (approximately 45.08%). Pairwise daily-return correlations were positive and ranged approximately from 0.52 to 0.65. These are descriptive sample findings, not causal conclusions.

## 4. Forecasting methodology
One-trading-session-ahead forecasts are evaluated using chronological 70% training, 15% validation, and 15% testing partitions, without random shuffling.

**Trading volume models**
1. Naïve last-observation persistence.
2. ADF-guided ARIMA(1,d,1) on log1p volume.
3. Random Forest Regression using lagged and rolling features.

**Daily return variance proxy models**
1. Previous squared-return persistence.
2. Gaussian GARCH(1,1).
3. Random Forest Regression using historical features.

Random Forest depth is selected using validation data. The final test segment is excluded from model selection. Performance metrics include MAE and RMSE, supplementary R-squared, and QLIKE for variance forecasts. Volume forecasts are evaluated in shares after reversing the log1p transformation.

Squared returns are a noisy proxy for latent variance; GARCH estimates conditional variance. These quantities are not identical and are interpreted accordingly.

## 5. Preliminary model comparison
Lowest-RMSE models in the recorded holdout experiment:

| Forecast target | Company | Lowest-RMSE model |
|---|---|---|
| Trading volume | AAPL | ARIMA(1,1,1) |
| Trading volume | AMZN | ARIMA(1,0,1) |
| Trading volume | GOOGL | Random Forest (depth 4) |
| Trading volume | MSFT | Random Forest (depth 4) |
| Trading volume | NVDA | Naïve persistence |
| Return variance proxy | AAPL | Random Forest (depth 4) |
| Return variance proxy | AMZN | Random Forest (depth 4) |
| Return variance proxy | GOOGL | Random Forest (depth 4) |
| Return variance proxy | MSFT | GARCH(1,1) |
| Return variance proxy | NVDA | GARCH(1,1) |

For volatility, QLIKE rankings differ from RMSE rankings for AAPL and MSFT. No single model is best for every company and target in this holdout period. These findings are preliminary and do not establish universal or future superiority.

## 6. Recorded implementation verification
The accompanying implementation package reported:
- Python compilation passed.
- 9 automated tests passed.
- Five-company experiment completed.
- 13,615 source observations processed.
- 30 model-metric rows generated.
- 12,180 model-prediction rows generated.
- GARCH estimation reported convergence for all five companies.
- Five EDA figures generated.

These are results recorded by the prior local run. They should be independently rerun in the research group's Windows environment before being treated as final verified results. A live dashboard browser check was not completed in that run.

## 7. Remaining work
1. Independently rerun tests and the experiment on the group's Windows machine.
2. Start and inspect the Streamlit dashboard locally.
3. Review assumptions, diagnostics, and preliminary findings with the advisor.
4. Confirm data-use and redistribution permissions before publishing raw Stooq files.
5. Complete the literature review and final thesis chapters in the university's required format.

This document reports the current empirical implementation and preliminary results; it is not the final dissertation.
