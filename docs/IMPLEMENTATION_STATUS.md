# Implementation status — 2026-12-04

## Added
- CSV loading, schema normalization, provenance hashes, missing/invalid/duplicate checks, and explicit failure on unresolved duplicate ticker-date rows.
- Log-return, squared-return, log-volume, rolling-volatility, lag, and rolling predictor engineering.
- Chronological 70/15/15 splits with exact date boundaries.
- Volume persistence, ARIMA(1,d,1), and Random Forest; squared-return persistence, Gaussian GARCH(1,1), and Random Forest.
- Validation-only Random Forest depth selection; fixed random seed; saved predictions and MAE/RMSE/QLIKE metrics.
- EDA descriptive statistics, return correlation, ADF diagnostics, and company-level time-series/distribution figures.
- Unit tests for target alignment, past-only rolling features, chronological split, and QLIKE.
- A research foundation draft.

## Not yet verified
The five raw Stooq CSV files are now present under raw/ (2,723 rows each). Independent structural inspection found no missing values, duplicate/invalid dates, non-positive OHLCV values, OHLC containment violations, or unsorted rows. Fractional volume values occur in AAPL, GOOGL, and MSFT and need source-methodology clarification. No empirical data-quality count, EDA finding, model result, or final comparison is therefore claimed. The code has been committed but has not been executed against the group's source files in this environment. Run tests and the complete pipeline locally, inspect model failures and data flags, and independently review forecast alignment before marking empirical stages complete.

## Next actions
1. Run the pipeline with --data-dir raw; the default input directory is now raw/.
2. Install dependencies in a clean Python 3.11 environment.
3. Run python -m pytest -q.
4. Run python research_pipeline.py --data-dir data/raw --output-dir outputs.
5. Review every quality flag and investigate unusual observations without automatic outlier deletion.
6. Verify model diagnostics and forecasts; document failures rather than hiding them.
7. Complete the literature matrix and evidence-based EDA interpretation.
8. Build the Streamlit interface after the CLI experiment is stable and reproducible.
