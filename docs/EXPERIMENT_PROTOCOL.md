# Empirical Experiment Protocol

## 1. Study scope
Five U.S.-listed technology companies: AAPL, AMZN, GOOGL, MSFT, and NVDA. The documented Stooq snapshot covers 2016-01-04 through 2026-10-30, with 2,723 daily records per company (13,615 total). Counts are provisional until regenerated from actual CSV inputs.

## 2. Data and provenance
Required raw fields: Date, Open, High, Low, Close, Volume, plus ticker identifier from filename or manifest. Preserve raw files unchanged. Record retrieval date, source URL, file size, SHA-256, and transformations. Do not commit raw data until redistribution terms have been checked.

No Adjusted Close is documented in the source snapshot. Close-to-close returns are price returns rather than dividend-adjusted total returns. Corporate actions can create discontinuities and must be considered during interpretation.

## 3. Variables and transformations
For company i on session t:
- Close-to-close log return: r[i,t] = ln(Close[i,t] / Close[i,t-1]).
- Squared-return proxy: v_proxy[i,t] = r[i,t]^2.
- Log volume: log_volume[i,t] = ln(1 + Volume[i,t]).
- Annualized rolling volatility (20 sessions): sqrt(252) × standard deviation of the trailing 20 daily log returns.

The first return and features requiring a full lookback window are undefined by construction. Do not fill them using future information.

Squared returns are a noisy proxy for latent variance. A GARCH conditional variance estimate is model-based conditional variance, not the observed squared-return proxy itself.

## 4. Forecasting design
Forecast horizon: next trading session (one-step ahead). Split each ticker chronologically into 70% training, 15% validation, and 15% test. Use deterministic boundaries and record exact dates and row counts. Never randomly shuffle time-series observations.

Transformations, imputation, feature scaling, model fitting, and parameter selection must respect temporal order. Model selection uses training/validation only. Test data are used once for final evaluation.

At forecast origin t, predictors may only use information available at or before t. Target at t+1 must be aligned explicitly. Unit tests should verify this shift.

## 5. Model set
### Trading volume
1. Persistence: forecast next-session volume using the latest observed volume.
2. ARIMA: fit on log1p(volume); use training-only stationarity diagnostics to guide differencing d, with ARIMA(1,d,1) as the specified candidate family. Record order and convergence.
3. Random Forest regression: use lagged and rolling predictors; select hyperparameters on validation data.

### Return variance proxy
1. Persistence: forecast next-session squared return using the latest observed squared return.
2. Gaussian GARCH(1,1): estimate conditional variance and generate one-step-ahead variance forecasts. Record convergence and parameter constraints.
3. Random Forest regression: use only historical predictors available at the forecast origin; select hyperparameters on validation data.

For every ticker/model, save parameters, validation selection, test predictions, and warnings/errors. Failed fits must be recorded, not silently omitted.

## 6. Evaluation
For actual y and forecast yhat:
- MAE = mean(abs(y - yhat)).
- RMSE = sqrt(mean((y - yhat)^2)).
- R-squared may be supplementary; it is not a substitute for forecast error.
- QLIKE is used for positive variance forecasts and a positive variance proxy, with exact formula and numerical safeguards documented in code.

Report volume errors in original share units after inverse-transforming forecasts from log1p space. Do not compare volume metrics across companies as if share scales were identical without qualification.

For variance forecasts, explain that the proxy is noisy and that GARCH conditional variance forecasts are evaluated against squared returns as an observable proxy. Include QLIKE and RMSE rankings because rankings may differ.

## 7. Required output artifacts
- Data inventory and provenance manifest.
- Data-quality report: invalid, missing, duplicate checks.
- Clean combined dataset (subject to data licensing).
- Feature dataset or reproducible feature-generation code.
- EDA summary tables and figures.
- Per-ticker split-boundary manifest.
- Model fit/parameter/convergence log.
- Test predictions with ticker, target, model, date, actual, forecast.
- Metrics table with ticker, target, model, MAE, RMSE, R² (if reported), QLIKE (variance only).
- Actual-versus-predicted figures.
- Environment/dependency record and reproducible run log.

## 8. Reproducibility acceptance
A clean environment must install dependencies, run automated tests, execute the pipeline using approved inputs, and regenerate output artifacts. Record versions, random seeds, command, timestamp, and output hashes. Document platform-dependent differences.
