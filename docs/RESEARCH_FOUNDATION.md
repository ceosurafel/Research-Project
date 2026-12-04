# Research foundation — working draft for advisor review

**Title:** A Comparative Evaluation of Statistical Time-Series and Machine-Learning Models for Forecasting Trading Volume and Daily Return Volatility: Evidence from Five U.S.-Listed Technology Companies (2016–2026).

## Problem focus
Trading volume and return variability have different time-series properties, and model performance may differ by firm and target. This study compares specified statistical and machine-learning approaches under a common one-session-ahead chronological evaluation design. This framing is provisional: the final literature gap must be demonstrated through a documented academic search and synthesis, not asserted in advance.

## General objective
To compare out-of-sample performance of selected statistical and machine-learning models for one-session-ahead trading-volume and daily-return variance-proxy forecasts for AAPL, AMZN, GOOGL, MSFT, and NVDA over 2016–2026.

## Specific objectives
1. Audit and prepare daily OHLCV data for the five selected companies.
2. Describe price, volume, return, and return-variability characteristics through EDA.
3. Implement persistence, ARIMA, and Random Forest for trading-volume forecasting.
4. Implement squared-return persistence, GARCH(1,1), and Random Forest for next-session squared-return forecasting.
5. Compare test forecasts using MAE and RMSE, with QLIKE additionally used for variance forecasts.
6. Examine whether relative model performance differs by company and evaluation metric.

## Research questions
1. What data-quality issues and descriptive time-series characteristics occur in the five companies' daily OHLCV records?
2. How do persistence, ARIMA, and Random Forest compare for one-session-ahead volume forecasts for each company?
3. How do squared-return persistence, GARCH(1,1), and Random Forest compare when next-session squared returns are the observable variance proxy?
4. Does relative model performance vary across companies and evaluation metrics?

## Operational definitions
- Daily log return: ln(Close_t / Close_(t-1)); uses unadjusted Close.
- Variance proxy: squared daily log return, r_t²; noisy and not latent conditional variance.
- Volume: daily shares traded; log1p transform for model fitting and inverse transform for share-unit errors.
- Forecast horizon: one trading session ahead.
- Split: chronological 70% train, 15% validation, 15% test, with no random shuffling.

## Scope and limitations
The study covers five selected U.S.-listed technology companies and the documented 2016–2026 Stooq daily OHLCV snapshot. Adjusted Close is not documented; returns are therefore not dividend-adjusted total returns and may be affected by corporate actions. Squared returns are an imperfect variance proxy. A single historical holdout cannot establish universal model superiority or live-market performance.

## Literature work outstanding
Search academic databases for equity-volume forecasting, ARCH/GARCH volatility modeling, machine-learning comparisons, and volatility forecast evaluation. Record search dates, databases, exact queries, inclusion/exclusion criteria, and full citations. Build a literature matrix covering data, period, variables, methods, metrics, findings, and limitations. Write the research gap only after this synthesis and advisor review.
