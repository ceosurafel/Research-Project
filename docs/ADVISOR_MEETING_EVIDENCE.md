# Advisor Meeting Evidence Register

Use this register to prepare evidence for Dr. Wudneh. Link each item to a committed file, generated artifact, or reproducible command. A narrative claim without supporting evidence is insufficient.

| Evidence item | Expected artifact | Current state |
|---|---|---|
| Approved title, problem, objectives, questions | docs/RESEARCH_FOUNDATION.md | Missing |
| Literature search and synthesis | docs/LITERATURE_REVIEW.md and literature matrix | Missing |
| Source provenance and data inventory | data/README.md and provenance manifest | Missing; raw files not committed |
| Data dictionary | docs/DATA_DICTIONARY.md | Added |
| Data quality audit | reports/data_quality.* | Not generated |
| EDA tables and figures | reports/eda/ | Not generated |
| Methodology and forecasting protocol | docs/EXPERIMENT_PROTOCOL.md | Added |
| Model parameters and convergence | reports/model_diagnostics.* | Not generated |
| Test forecasts and metrics | reports/predictions.* and reports/metrics.* | Not generated |
| Reproducible experiment log | reports/run_manifest.* | Not generated |
| Working software demo | app/ or documented CLI | Not present in repository tree |
| Thesis chapters | thesis/ | Not present |
| Advisor progress summary | docs/ADVISOR_PROGRESS_REPORT.md | Existing; preliminary claims require rerun |

## Review rule
Before the meeting, open each artifact from a clean checkout and verify that its contents match the progress report. If an item is unavailable, report it as outstanding rather than implying completion.
