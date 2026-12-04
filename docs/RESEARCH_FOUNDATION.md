# Research foundation

**Working title:** A Comparative Evaluation of Statistical Time-Series and Machine-Learning Models for Forecasting Trading Volume and Daily Return Volatility: Evidence from Five U.S.-Listed Technology Companies (2016–2026).

This document records the current research direction. It is a working draft and should be updated after the literature review and the advisor's comments.

## What the study examines

The study compares selected statistical and machine-learning methods for forecasting trading volume and daily return variability. The analysis covers five U.S.-listed technology companies: Apple, Amazon, Alphabet, Microsoft and NVIDIA.

The comparison will use the same forecast horizon and chronological evaluation approach for each company. The aim is to understand how model performance differs by company and forecasting target, rather than to claim that one method is always best.

## General objective

To compare the out-of-sample performance of selected statistical time-series and machine-learning models when forecasting next-session trading volume and a daily-return variance proxy for five U.S.-listed technology companies over 2016–2026.

## Specific objectives

1. Check and prepare the daily OHLCV data for the five selected companies.
2. Describe the main patterns in prices, trading volume, daily returns and return variability.
3. Compare persistence, ARIMA and Random Forest for next-session trading-volume forecasts.
4. Compare squared-return persistence, GARCH(1,1) and Random Forest for next-session squared-return forecasts.
5. Evaluate the forecasts using MAE and RMSE, with QLIKE also used for variance forecasts.
6. Examine whether the relative performance of the models differs across companies and evaluation measures.

## Research questions

1. What data-quality issues and time-series patterns are present in the five companies' daily OHLCV data?
2. How do persistence, ARIMA and Random Forest compare when forecasting next-session trading volume?
3. How do squared-return persistence, GARCH(1,1) and Random Forest compare when forecasting next-session squared returns?
4. Does model performance differ across the five companies and the evaluation measures?

## Key definitions

- **Daily log return:** the natural logarithm of today's closing price divided by the previous trading session's closing price.
- **Squared daily return:** the daily log return multiplied by itself. It is used as an observable, but noisy, proxy for return variance.
- **Trading volume:** the number recorded in the source file for shares traded during a session.
- **Forecast horizon:** one trading session ahead.
- **Data split:** 70% training, 15% validation and 15% testing, kept in date order.

## Scope and limitations

The study uses the five selected companies and the Stooq daily OHLCV files currently covering 2016–2026. The files do not contain Adjusted Close, so the calculated returns are not dividend-adjusted total returns. Corporate actions may affect the return series. Squared returns are an imperfect proxy for variance, while GARCH produces a model-based conditional variance estimate. These measures need to be distinguished when discussing the results.

## Literature review still needed

The group needs to review academic work on trading-volume forecasting, ARCH/GARCH volatility models, machine-learning approaches to financial forecasting and forecast evaluation. The research gap should be written after comparing the evidence in those studies, not assumed in advance.
