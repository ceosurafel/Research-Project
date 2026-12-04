# Proposed forecasting procedure

This document describes how the group plans to carry out the model comparison. It is a working methodology document; the full experiment has not yet been completed.

## 1. Companies and data

The study covers Apple (AAPL), Amazon (AMZN), Alphabet (GOOGL), Microsoft (MSFT) and NVIDIA (NVDA). The daily OHLCV files were downloaded from Stooq and currently cover 4 January 2016 to 30 October 2026.

The group will keep the original files unchanged and record the source, retrieval date, file sizes and file hashes. Data checks will cover missing values, duplicate dates, invalid values, chronological order and consistency between open, high, low and close.

The source files do not contain Adjusted Close. Returns calculated from Close are not dividend-adjusted total returns. This limitation will be considered when interpreting the results.

## 2. Measures used in the study

For each company, the daily log return will be calculated as:

`r_t = ln(Close_t / Close_{t-1})`

The squared daily return will be used as an observable proxy for return variance:

`v_t = r_t^2`

Trading volume will be transformed using:

`logVolume_t = ln(1 + Volume_t)`

A 20-session rolling standard deviation of daily returns, annualised using √252, will be used in the descriptive analysis.

Squared returns are noisy observations of return variability. GARCH estimates conditional variance from the model. These are related but different quantities, and the report will explain this distinction.

## 3. Forecasting approach

The planned forecast horizon is one trading session ahead. For each company, observations will be kept in date order and divided into:

- 70% for model training;
- 15% for validation and model selection;
- 15% for final testing.

The test period will not be used to choose model settings. At each forecast date, predictors must use information available on or before that date.

## 4. Models to compare

**Trading volume**

1. Naïve persistence: use the latest observed volume as the next-session forecast.
2. ARIMA: fit an ARIMA(1,d,1) model to log-transformed volume, with the differencing choice guided by a stationarity check on training data.
3. Random Forest: use lagged and rolling historical features, with model settings selected using the validation period.

**Squared daily return**

1. Persistence: use the latest observed squared return as the next-session forecast.
2. GARCH(1,1): estimate conditional variance and produce a one-session-ahead variance forecast.
3. Random Forest: use historical return and volume features to forecast the next squared return.

The group will record model settings, convergence warnings and any failed fits. A model failure should be reported rather than silently left out of the comparison.

## 5. How the forecasts will be evaluated

The main measures will be:

- **MAE:** average absolute difference between actual and forecast values.
- **RMSE:** square root of the average squared forecast error.
- **R-squared:** supplementary information where useful; it will not replace forecast-error measures.
- **QLIKE:** an additional measure for evaluating positive variance forecasts against the squared-return proxy.

Volume errors will be converted back to the original volume scale before reporting. Comparisons between companies will take account of the fact that their trading-volume scales differ.

## 6. Outputs needed from the experiment

The completed analysis should produce a data-quality report, descriptive statistics, EDA charts, exact train/validation/test date ranges, model settings and diagnostics, saved test predictions, and a model-comparison table for each company and target.

The group will rerun the experiment from a clean environment and check that the reported results can be reproduced before presenting them as findings.
