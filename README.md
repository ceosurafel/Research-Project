# Stock Trading Volume and Return Volatility Research

**Debre Berhan University — Department of Data Science**

This repository contains the working materials for our study:

*A Comparative Evaluation of Statistical Time-Series and Machine-Learning Models for Forecasting Trading Volume and Daily Return Volatility: Evidence from Five U.S.-Listed Technology Companies (2016–2026).*

The study focuses on Apple (AAPL), Amazon (AMZN), Alphabet (GOOGL), Microsoft (MSFT) and NVIDIA (NVDA), using daily historical OHLCV data obtained from Stooq.

## Current progress

The five company CSV files are in `data/raw/`. The group has drafted the research foundation, data dictionary and experiment protocol, and has started a Python pipeline for data preparation and forecasting.

The work is still in progress. The pipeline has not yet been run and independently checked from beginning to end against the supplied data. No model results in this repository should be treated as final until that verification is complete.

For a plain-language summary, see [Progress Report](Progress%20Report.md).

## Project files

- `Progress Report.md` — summary prepared for the advisor.
- `data/raw/` — the five supplied company datasets.
- `docs/RESEARCH_FOUNDATION.md` — working research problem, objectives and questions.
- `docs/DATA_DICTIONARY.md` — description of the source and derived variables.
- `docs/EXPERIMENT_PROTOCOL.md` — proposed forecasting and evaluation procedure.
- `docs/RESEARCH_COMPLETION_CHECKLIST.md` — the group's internal task tracker.
- `research_pipeline.py` — first version of the analysis pipeline.
- `tests/` — initial automated checks for selected pipeline functions.

## Running the analysis

Use Python 3.11 or later. In PowerShell, from the repository folder:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe research_pipeline.py --data-dir data/raw --output-dir outputs
```

The tests and full pipeline still need to be run and reviewed in the group's environment before their outputs can be reported as verified research findings.

## Data note

The supplied files do not include Adjusted Close. Returns calculated from Close are therefore not dividend-adjusted total returns. The fractional volume values found in some files also need to be checked against the source's data conventions. See the progress report and data dictionary for these limitations.
