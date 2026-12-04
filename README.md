# Stock Trading Volume & Return Volatility Forecasting Research Platform

A reproducible research application for the Debre Berhan University Data Science project:

> **A Comparative Evaluation of Statistical Time-Series and Machine-Learning Models for Forecasting Trading Volume and Daily Return Volatility: Evidence from Five U.S.-Listed Technology Companies (2016–2026)**

The selected companies are Apple (AAPL), Amazon (AMZN), Alphabet (GOOGL), Microsoft (MSFT), and NVIDIA (NVDA). Historical daily OHLCV files were downloaded from [Stooq](https://stooq.com/db/h/).

## Data
Place AAPL.csv, AMZN.csv, GOOGL.csv, MSFT.csv, and NVDA.csv in data/raw/. Expected columns: Date, Open, High, Low, Close, Volume. The supplied snapshot has 2,723 observations per ticker (13,615 total), 2016-01-04 through 2026-10-30.

Raw market CSVs are excluded from Git pending confirmation of redistribution rights. Keep them locally or upload CSV/ZIP through the dashboard. The supplied data do not contain Adjusted Close; returns calculated from Close are not dividend-adjusted total returns and may be affected by corporate actions.

## Capabilities
- CSV/ZIP loading and data-quality audit.
- Leak-safe next-session feature engineering.
- Descriptive statistics, return correlations, ADF diagnostics, and EDA charts.
- Chronological 70%/15%/15% train/validation/test evaluation, without shuffling.
- Volume models: persistence, ADF-guided ARIMA(1,d,1), Random Forest.
- Variance-proxy models: squared-return persistence, Gaussian GARCH(1,1), Random Forest.
- Validation-based Random Forest depth selection; MAE/RMSE and QLIKE reporting.
- Streamlit dashboard and reproducible CLI experiment.

## Windows setup (PowerShell)
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Run analysis and tests:
```powershell
.\.venv\Scripts\python.exe run_experiment.py --output-dir outputs
.\.venv\Scripts\python.exe -m pytest -q
```

Launch dashboard:
```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```
Open http://localhost:8501. Or run scripts/run_windows.ps1.

## Methodology and limitations
Forecast horizon is one trading session. The variance target is next-session squared close-to-close log return, a noisy proxy for latent variance; GARCH forecasts conditional variance. Compare models within the same ticker and target. Results are one historical holdout backtest, not live forecasts or investment advice. See docs/RESEARCH_METHOD.md, docs/RESULTS_AND_FINDINGS.md, and docs/VALIDATION_REPORT.md.

Do not commit .venv, secrets, raw CSVs, or generated observation-level outputs. Confirm Stooq data-use terms before redistribution.
