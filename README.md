# Stock Trading Volume & Return Volatility Forecasting Research

**Debre Berhan University — Department of Data Science**

> A Comparative Evaluation of Statistical Time-Series and Machine-Learning Models for Forecasting Trading Volume and Daily Return Volatility: Evidence from Five U.S.-Listed Technology Companies (2016–2026).

Companies: Apple (AAPL), Amazon (AMZN), Alphabet (GOOGL), Microsoft (MSFT), and NVIDIA (NVDA). Source: daily OHLCV data downloaded from Stooq.

## Data
Place AAPL.csv, AMZN.csv, GOOGL.csv, MSFT.csv, and NVDA.csv in data/raw/. Expected fields: Date, Open, High, Low, Close, Volume. See data/README.md. Raw data are excluded from Git until redistribution rights are confirmed. Previously reported row counts and dates are provisional until freshly audited.

## Windows setup (PowerShell)
    py -3.11 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install --upgrade pip
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt

## Run tests and empirical pipeline
    .\.venv\Scripts\python.exe -m pytest -q
    .\.venv\Scripts\python.exe research_pipeline.py --data-dir data/raw --output-dir outputs

Outputs include data_quality_report.json, clean_ohlcv.csv, engineered_features.csv, EDA tables and figures, predictions.csv, metrics.csv, and run_manifest.json.

## Models
Volume: persistence, ARIMA(1,d,1) on log1p(volume), Random Forest.
Variance proxy: squared-return persistence, Gaussian GARCH(1,1), Random Forest.
Forecast horizon: one trading session. Chronological split: 70%/15%/15%. Random Forest depth is selected on validation data. MAE/RMSE are reported for both targets; QLIKE is additionally reported for variance forecasts. Volume errors are inverse-transformed to shares.

## Limitations
Squared returns are a noisy variance proxy, not latent variance; GARCH forecasts conditional variance. The source snapshot does not document Adjusted Close, so returns are not dividend-adjusted total returns and may be affected by corporate actions. This is a historical holdout comparison, not a live forecasting service or investment recommendation.

## Research documents
- docs/RESEARCH_COMPLETION_CHECKLIST.md
- docs/EXPERIMENT_PROTOCOL.md
- docs/DATA_DICTIONARY.md
- docs/RESEARCH_FOUNDATION.md
- docs/ADVISOR_MEETING_EVIDENCE.md
- docs/IMPLEMENTATION_STATUS.md

No empirical results are verified until the pipeline is run against the actual five source files and the outputs are reviewed and reproduced.
