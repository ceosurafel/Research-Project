# Research Progress Report

**Debre Berhan University**  
**Department of Data Science**  
**Date:** 4 December 2026

## Research title

*A Comparative Evaluation of Statistical Time-Series and Machine-Learning Models for Forecasting Trading Volume and Daily Return Volatility: Evidence from Five U.S.-Listed Technology Companies (2016–2026).*

## Research group

- Surafel Arega
- Eyob Mulugeta
- Abebech Asnake

## 1. Purpose of this report

This report summarises the work completed so far, the materials prepared for the study, and the work that remains. It is intended as a progress update for Dr. Fekade. The research is still in progress; the results described below should not be read as final findings.

## 2. Research direction

The study looks at whether statistical time-series methods and machine-learning methods perform differently when forecasting trading volume and daily return volatility for five U.S.-listed technology companies.

The companies selected are:

- Apple (AAPL)
- Amazon (AMZN)
- Alphabet (GOOGL)
- Microsoft (MSFT)
- NVIDIA (NVDA)

The main objective is to compare the forecasting performance of the selected models for each company. The working research questions and objectives have been drafted and are included in the research foundation document.

## 3. Work completed so far

### 3.1 Dataset collection

Daily historical stock data were downloaded from [Stooq](https://stooq.com/db/h/). The five company files have been added to the project repository.

| Company | Ticker | Records in supplied file |
|---|---|---:|
| Apple | AAPL | 2,723 |
| Amazon | AMZN | 2,723 |
| Alphabet | GOOGL | 2,723 |
| Microsoft | MSFT | 2,723 |
| NVIDIA | NVDA | 2,723 |
| **Total** | | **13,615** |

The supplied files cover 4 January 2016 to 30 October 2026. These counts and dates describe the files currently in the repository and will be confirmed again by the reproducible data-preparation run.

### 3.2 Initial review of the data

The five CSV files were inspected for their structure and basic data problems. The preliminary inspection found:

- No missing values in the required date and OHLCV fields.
- No duplicate dates within the individual company files.
- No invalid dates or records out of chronological order.
- No non-positive prices or trading-volume values.
- No obvious inconsistencies between the reported daily high, low, open and close.

One issue still needs attention: some volume values in the AAPL, GOOGL and MSFT files contain decimal fractions. Since trading volume is normally recorded as a whole number of shares, the group needs to check how these values were produced and document the source's convention before treating them as share counts.

### 3.3 Research preparation

The group has prepared working drafts covering:

- The research problem, objectives and research questions.
- The study scope and the main limitations of the available data.
- The variables to be used and how the derived measures will be calculated.
- The proposed forecasting procedure and model comparison approach.
- A data dictionary describing the source fields and planned derived variables.

These documents are drafts for review and may be revised after the advisor's feedback and the literature review.

### 3.4 Initial technical work

A first version of a Python research pipeline has been added to the repository. It is intended to support data loading, data checks, feature preparation, exploratory analysis, model fitting and evaluation.

The planned model comparisons are:

| Forecasting target | Models being considered |
|---|---|
| Trading volume | Naïve persistence, ARIMA and Random Forest |
| Squared daily return (variance proxy) | Squared-return persistence, GARCH(1,1) and Random Forest |

The planned evaluation uses a one-trading-session-ahead forecast. The data will be divided in chronological order into training, validation and testing periods (70%, 15% and 15%). The proposed measures are MAE and RMSE, with QLIKE also used for variance forecasts.

The pipeline and test files have been committed, but the complete experiment has not yet been run and checked against the five supplied datasets. For that reason, no model ranking or forecasting result is presented here as a verified finding.

## 4. Important data limitation

The supplied files contain Open, High, Low, Close and Volume fields. They do not include an Adjusted Close field. Returns calculated from Close will therefore be price returns, not dividend-adjusted total returns. Corporate actions may also affect the return series. This limitation will be explained in the methodology and considered when interpreting the results.

## 5. Work currently in progress

The next part of the work is to:

1. Confirm the source details and investigate the fractional volume values.
2. Run the data-preparation pipeline and save a complete data-quality report.
3. Produce the exploratory charts, summary statistics and stationarity checks.
4. Review the methodology and confirm the forecasting design.
5. Run the six model configurations for all five companies.
6. Save the forecasts and calculate the evaluation measures.
7. Review the results and compare them with relevant academic studies.
8. Continue the literature review and prepare the methodology chapter.

## 6. Work not yet completed

At this stage, the group has not completed the full literature review, final empirical analysis, model comparison, results and discussion chapters, or final research application. The automated tests and the full experiment also still need to be run in a clean environment and their outputs reviewed.

The group will only report model performance as a finding after the experiment has been run, the saved predictions and metrics have been checked, and the results have been reproduced.

## 7. Guidance requested from the advisor

The group would appreciate feedback on the following points before proceeding further:

1. Whether the selected companies and 2016–2026 study period are appropriate.
2. Whether the proposed comparison of persistence, ARIMA, Random Forest and GARCH is suitable for the research objectives.
3. Whether squared daily returns are an acceptable observable proxy for the variance-forecasting comparison, alongside GARCH conditional variance forecasts.
4. Whether the proposed chronological 70%/15%/15% split and one-session forecast horizon are appropriate.
5. Any changes recommended for the scope, methodology or literature review.

## 8. Closing

The group has selected the study direction, collected the five company datasets, completed an initial structural review of the files, and prepared the first drafts of the research framework and analysis pipeline. The next priority is to complete and verify the empirical analysis, then use the findings to develop the results and discussion chapters.

We welcome the advisor's comments and recommendations before moving to the next stage of the research.
