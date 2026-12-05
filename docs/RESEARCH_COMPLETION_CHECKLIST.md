# Research Completion Checklist

**Study:** A Comparative Evaluation of Statistical Time-Series and Machine-Learning Models for Forecasting Trading Volume and Daily Return Volatility: Evidence from Five U.S.-Listed Technology Companies (2016–2026).  
**Advisor:** Dr. Fekade  
**Group:** Surafel Arega (1601636), Eyob Mulugeta (1601162), Abebech Asnake (1601465)

This is the working record of academic and technical completion. A task is not complete merely because it is described in a report: its evidence must exist, be reproducible, and be reviewed by the group.

## Status definitions
- **Not started** — no implementation or evidence is present.
- **In progress** — work exists but is incomplete or not verified.
- **Needs verification** — a prior result is recorded, but it must be reproduced from the current source data.
- **Blocked** — requires a decision, source file, permission, or advisor input.
- **Complete** — evidence is committed and the group has checked it.

> Status update (2026-12-04): a first reproducible Python pipeline and unit-test suite are now committed. The five source CSVs are present in data/raw/ (2,723 rows each; 13,615 total). Independent structural checks found zero missing values, duplicate/invalid dates, non-positive values, OHLC containment violations, or out-of-order rows. Fractional volume values occur in AAPL (2,664 rows), GOOGL (2,683), and MSFT (2,237) and require source-methodology review. The first GitHub Actions execution passed unit tests and completed data preparation, EDA and forecasting, but the output-validation step identified a GARCH indexing error for all five companies. That error has been corrected. The corrected run is in progress; until it passes and its metrics and diagnostics are reviewed, model rankings and empirical findings remain unverified.

## Stage 1 — Research foundation
| Task | Status | Required evidence / acceptance criterion |
|---|---|---|
| Confirm approved title and scope | In progress | Written advisor confirmation or approved proposal |
| Finalize research problem statement | In progress | Chapter 1 problem statement with supporting sources |
| Finalize general and specific objectives | In progress | Objectives mapped to measurable experiment outputs |
| Finalize research questions | In progress | Each question answerable from planned data and analysis |
| Define significance and contribution | Not started | Explicit contribution without overstating novelty |
| Define scope, assumptions, limitations | In progress | Population, period, variables, constraints, data caveats |
| Conduct systematic literature search | Not started | Search strategy, databases, keywords, inclusion/exclusion criteria |
| Build literature evidence matrix | Not started | Author/year, context, data, methods, metrics, findings, limitations |
| Synthesize research gap | Not started | Evidence-based comparison showing what remains unanswered |
| Align title, problem, objectives, questions, methods | In progress | Traceability matrix with no contradictions |

## Stage 2 — Dataset collection and quality assurance
Documented scope: Stooq daily OHLCV for AAPL, AMZN, GOOGL, MSFT, NVDA; observed dates 2016-01-04 to 2026-10-30; 2,723 rows per ticker (13,615 total). Re-audit the actual files before relying on these counts.

| Task | Status | Required evidence / acceptance criterion |
|---|---|---|
| Preserve original source files | In progress | Five source CSVs committed under data/raw/; confirm source redistribution terms |
| Record source URL, retrieval date, file hashes | In progress | Data provenance manifest |
| Confirm redistribution permission | Blocked | Terms review; do not publish raw data without permission |
| Validate ticker, schema, column types | Needs verification | Automated schema report |
| Standardize dates and chronological order | Needs verification | Reproducible preparation script |
| Check duplicate ticker-date rows | Needs verification | Duplicate count and affected-row report |
| Check missing OHLCV values | Needs verification | Per-column/per-ticker missingness table |
| Check non-positive prices and volumes | Needs verification | Invalid-value report |
| Check OHLC consistency | Needs verification | Rule-based violation report |
| Investigate outliers and unusual changes | Not started | Flagged observations and documented treatment; no automatic deletion |
| Explain missing/invalid data handling | Not started | Explicit reproducible policy |
| Create combined long-format dataset | Needs verification | One row per ticker-date; stable schema |
| Create data dictionary | Complete | docs/DATA_DICTIONARY.md |
| Produce data-quality report | Not started | Machine-generated CSV/Markdown/JSON report |

**Data caveat:** The source files are documented as OHLCV without Adjusted Close. Close-to-close returns are not dividend-adjusted total returns; corporate actions may affect measured returns.

## Stage 3 — Feature engineering and exploratory analysis
| Task | Status | Required evidence / acceptance criterion |
|---|---|---|
| Calculate daily log returns | Needs verification | Formula and ticker-wise output; first return undefined by construction |
| Calculate squared daily returns | Needs verification | Clearly labelled noisy variance proxy |
| Calculate log1p trading volume | Needs verification | Transformation and inverse-transform documented |
| Create lagged/rolling predictors | Needs verification | Feature definitions and forecast-origin alignment |
| Test feature/target alignment | Not started | Tests prove predictors use only information available at forecast time |
| Produce descriptive statistics | Needs verification | Company-wise summary table with units |
| Plot historical closing prices | Needs verification | Clearly labelled comparable scale/indexing |
| Plot trading-volume histories | Needs verification | Per-company or faceted plots |
| Plot daily-return distributions | Needs verification | Per-company distributions |
| Plot annualized rolling 20-session volatility | Needs verification | Formula and annualization convention stated |
| Calculate return correlation matrix | Needs verification | Pairwise correlations and sample period |
| Run ADF stationarity diagnostics | Needs verification | Statistic, p-value, lag choice, critical values, interpretation |
| Interpret EDA findings | Not started | Written evidence-based discussion |
| Investigate unusual patterns | Not started | Plausible context; no unsupported causal claims |

## Stage 4 — Forecasting methodology and model development
Forecast horizon: one trading session ahead. Proposed split: chronological 70% train / 15% validation / 15% test, no random shuffling. Record exact boundaries and per-company row counts.

| Target | Model | Status | Required evidence |
|---|---|---|---|
| Trading volume | Naïve persistence | Needs verification | Test predictions and evaluation record |
| Trading volume | ARIMA(1,d,1), d guided by training-only diagnostics | Needs verification | Selected order, diagnostics, convergence, predictions |
| Trading volume | Random Forest | Needs verification | Feature list, validation-selected parameters, predictions |
| Return variance proxy | Previous squared-return persistence | Needs verification | Test predictions and evaluation record |
| Return variance proxy | Gaussian GARCH(1,1) | Needs verification | Fit summary, convergence, conditional variance forecasts |
| Return variance proxy | Random Forest | Needs verification | Feature list, validation-selected parameters, predictions |

For every model and ticker: fit on training only; tune on validation only; keep test untouched until final evaluation; save predictions, actuals, timestamps, parameters and diagnostics; check finite values, non-negative variance forecasts and convergence; record versions and random seeds; verify all predictors are available at forecast origin. Failed fits must be recorded, not silently omitted.

**Interpretation distinction:** Squared returns are a noisy realized-variance proxy. GARCH conditional variance is a model-based conditional expectation. They are related but not identical; explain the evaluation choice and its limitation.

## Stage 5 — Evaluation and comparison
| Task | Status | Required evidence / acceptance criterion |
|---|---|---|
| Calculate MAE for each model/ticker/target | Needs verification | Metric table from saved test predictions |
| Calculate RMSE | Needs verification | Metric table from saved test predictions |
| Calculate supplementary R² | Needs verification | Defined and interpreted cautiously |
| Calculate QLIKE for variance forecasts | Needs verification | Positive forecast handling and documented formula |
| Compare models for all five companies | Needs verification | Complete comparison table |
| Identify best model by target and ticker | Needs verification | Ranking metric explicitly stated |
| Compare RMSE and QLIKE rankings | Needs verification | Explain ranking disagreements |
| Plot actual vs predicted | Needs verification | Same test timestamps and units |
| Inspect residuals/forecast errors | Not started | Error distribution and diagnostics |
| Check robustness/sensitivity | Not started | At least one defensible sensitivity analysis |
| Rerun full experiment from clean environment | Blocked | Reproducible command, logs, test output, output hashes |
| Group review of results | Not started | Review notes and sign-off |

## Stage 6 — Results, discussion, and conclusion
| Task | Status | Required evidence |
|---|---|---|
| Present and interpret EDA findings | Not started | Chapter 4 narrative tied to tables/figures |
| Present volume forecast findings | Not started | Results and metric interpretation |
| Present variance forecast findings | Not started | Results and metric interpretation |
| Compare statistical and ML approaches | Not started | Evidence-led discussion by ticker and target |
| Explain cross-company differences | Not started | No causal claims not tested |
| Compare findings with prior studies | Not started | Literature-linked discussion |
| Answer every research question | Not started | Explicit question-to-result mapping |
| State contribution and implications | Not started | Claims proportionate to evidence |
| Document limitations and future work | In progress | Adjusted-close, proxy, sample, model limitations |
| Write conclusion and recommendations | Not started | Follows results; no unsupported claims |

## Stage 7 — Software and reproducibility
| Task | Status | Required evidence |
|---|---|---|
| Commit source code and dependency specification | In progress | research_pipeline.py and requirements.txt committed; clean installation still to be tested |
| Implement data loading and validation | In progress | CSV loader, schema checks, hashes, missing/duplicate/invalid checks committed; needs execution on raw files |
| Implement preparation and feature engineering | In progress | Returns, squared returns, log volume, lagged and rolling features committed; needs data-level verification |
| Implement EDA outputs | In progress | Descriptive statistics, correlations, ADF diagnostics, and chart generation committed; artifacts not yet generated |
| Implement six model configurations | In progress | Six model configurations committed; fit/convergence and forecast alignment require local verification |
| Save predictions and metric outputs | In progress | CSV output generation for predictions and MAE/RMSE/QLIKE committed; no actual outputs until source data run |
| Build and verify research interface | Not started | Local end-to-end browser test |
| Add error handling and logging | Not started | Clear failures; no silent omissions |
| Add automated tests | In progress | tests/test_research_pipeline.py committed; execution result not yet available |
| Reconcile interface with experiment outputs | Not started | Reconciliation test |
| Document clean setup and run commands | In progress | Python 3.11 setup and CLI commands documented; clean-install verification pending |

## Stage 8 — Final academic document
| Task | Status | Required evidence |
|---|---|---|
| Chapter 1: Introduction | Not started | Complete and advisor-reviewed |
| Chapter 2: Literature Review | Not started | Critical synthesis and research gap |
| Chapter 3: Research Methodology | In progress | Reproducible methods and justified choices |
| Chapter 4: Results and Discussion | Not started | Verified results, figures, tables, interpretation |
| Chapter 5: Conclusion and Recommendations | Not started | Answers objectives/questions |
| References | Not started | Required consistent citation style |
| Figure/table numbering and captions | Not started | Every figure/table cited and discussed |
| University formatting compliance | Not started | Department/faculty template checked |
| Proofreading and consistency audit | Not started | Names, dates, symbols, units and equations consistent |

## Immediate milestone for Dr. Fekade
1. Approved problem, objectives, and research questions.
2. Data provenance, company inventory, data dictionary, and fresh quality report.
3. EDA figures with written interpretations.
4. Methodology with formulas, forecast horizon, split boundaries, leakage controls.
5. All six model configurations run for all five tickers.
6. Test prediction files and MAE/RMSE/QLIKE comparison tables.
7. Reproducible rerun log and known limitations.
8. Initial literature matrix and draft research-gap synthesis.
9. Updated progress report distinguishing verified results from previously recorded results.

## Evidence log
Record commit, output path, command, date, and reviewer whenever an item is completed.

| Date | Task/output | Evidence | Verified by |
|---|---|---|---|
| 2026-12-04 | Initial advisor progress report and README committed | Repository history | Group verification pending |
