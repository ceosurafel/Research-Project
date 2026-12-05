# Advisor Meeting Evidence Register

Use this register to prepare evidence for Dr. Fekade. Link each item to a committed file, generated artifact, or reproducible command. A narrative claim without supporting evidence is insufficient.

| Evidence item | Expected artifact | Current state |
|---|---|---|
| Approved title, problem, objectives, questions | docs/RESEARCH_FOUNDATION.md | Missing |
| Literature search and synthesis | docs/LITERATURE_REVIEW.md and literature matrix | Missing |
| Source provenance and data inventory | data/README.md and provenance manifest | Five source CSVs present under data/raw/; source provenance and redistribution review outstanding |
| Data dictionary | docs/DATA_DICTIONARY.md | Added |
| Data quality audit | outputs/data_quality_report.json | Generator implemented; source data now available; generated report still pending |
| EDA tables and figures | outputs/eda/ | Generator implemented; not run (source data available under data/raw/) |
| Methodology and forecasting protocol | docs/EXPERIMENT_PROTOCOL.md | Added |
| Model parameters and convergence | outputs/run_manifest.json and model diagnostics | Pipeline records split boundaries and failures; complete diagnostics review outstanding |
| Test forecasts and metrics | outputs/predictions.csv and outputs/metrics.csv | Output generation implemented; no empirical run yet |
| Reproducible experiment log | reports/run_manifest.* | Not generated |
| Reproducible experiment CLI | research_pipeline.py | Implemented; requires local execution and verification |
| Thesis chapters | thesis/ | Not present |
| Advisor progress summary | docs/ADVISOR_PROGRESS_REPORT.md | Existing; preliminary claims require rerun |

## Review rule
Before the meeting, open each artifact from a clean checkout and verify that its contents match the progress report. If an item is unavailable, report it as outstanding rather than implying completion.
