# BSc Data Science Research Project

## Title page

**College:** [Insert the official college name used by Debre Berhan University]  
**Department:** Data Science  
**Programme:** BSc Data Science  

**Research title:**  
*A Comparative Evaluation of Statistical Time-Series and Machine-Learning Models for Forecasting Trading Volume and Daily Return Volatility: Evidence from Five U.S.-Listed Technology Companies (2016–2026)*

**Group members:**

| Student | Student ID |
|---|---|
| Surafel Arega | 1601636 |
| Eyob Mulugeta | 1601162 |
| Abebech Asnake | 1601465 |

**Supervisor:** Dr. Fekade  
**Submitted to:** Department of Data Science, Debre Berhan University  
**Date:** December 2026

> **Draft status:** This is the working research manuscript. The research design and initial software are documented, but the full experiment has not yet produced independently verified results. The Results, Discussion and final Abstract must be completed from the generated experiment outputs. No findings or model rankings have been invented to fill those sections.

---

## Abstract

**To be completed after the empirical experiment.** The department's template requires a 150–250 word abstract covering the study background, objective, methods, key results and conclusion. The group should not write the results or conclusion portion until the five-company experiment has been run, its outputs checked and the findings interpreted. The final abstract should briefly identify the five companies, the 2016–2026 daily OHLCV data, the one-session-ahead comparison of persistence, ARIMA, Random Forest and GARCH models, the chronological evaluation design, and the principal verified findings.

---

# 1. Introduction

## 1.1 Background of the study

Financial markets generate large volumes of daily information, including prices and the number of shares traded. Two important aspects of this information are trading volume and the variability of returns. Trading volume describes the level of market activity, while return variability is commonly used to describe the uncertainty and risk associated with price movements.

Trading volume and price changes are related, but the relationship is not simple. Karpoff (1987) reviewed empirical and theoretical work on the price–volume relationship and reported that trading volume is positively associated with the magnitude of price changes. Campbell, Grossman and Wang (1993) also examined the relationship between trading volume and the serial correlation of stock returns. Their findings provide a reason to study trading activity and return behaviour together rather than treating volume as an unrelated variable.

Financial return series also show periods in which large movements tend to be followed by further large movements. This changing level of uncertainty is known as conditional heteroscedasticity. Engle (1982) introduced the ARCH model to represent time-varying conditional variance. Bollerslev (1986) extended this framework through the Generalized ARCH (GARCH) model, which allows past conditional variance to contribute to current conditional variance.

Alongside statistical time-series methods, machine-learning models can learn nonlinear relationships from historical observations. Random Forest, introduced by Breiman (2001), combines multiple decision trees and can be used for regression. Its ability to model nonlinear relationships makes it a useful candidate for comparison with more traditional time-series approaches. However, model complexity alone does not establish better forecasting performance. Models must be compared using the same forecast horizon, information set and out-of-sample observations.

This study examines five U.S.-listed technology companies—Apple, Amazon, Alphabet, Microsoft and NVIDIA—using daily historical data from 2016 to 2026. It compares statistical and machine-learning approaches for forecasting next-session trading volume and a daily-return variance proxy.

## 1.2 Statement of the problem

Trading volume and return variability are important characteristics of financial-market activity. However, their time-series behaviour can differ across companies and periods. A method that forecasts one company's trading volume accurately may not perform equally well for another company. Similarly, a model that performs well for volume forecasting may not be suitable for forecasting return variance.

The research problem is therefore not simply to build a forecasting model, but to determine how selected statistical and machine-learning models compare under a consistent evaluation procedure across several companies and two different forecasting targets.

The available source data also require careful treatment. The downloaded files contain Open, High, Low, Close and Volume fields but do not contain an Adjusted Close field. Returns calculated from Close are consequently price returns rather than dividend-adjusted total returns. Some volume observations are fractional, so the source's adjustment convention must be clarified before volume is interpreted as a literal whole-share count.

A further methodological issue concerns volatility measurement. Daily squared returns are observable but noisy proxies for latent return variance, whereas GARCH estimates a model-based conditional variance. The difference must be acknowledged when evaluating and interpreting variance forecasts.

## 1.3 Research questions

1. What data-quality characteristics and time-series patterns are present in the daily OHLCV data for the five selected companies?
2. How do naïve persistence, ARIMA and Random Forest compare in forecasting next-session trading volume?
3. How do squared-return persistence, GARCH(1,1) and Random Forest compare in forecasting next-session squared daily returns?
4. Does forecasting performance differ across the five companies and the evaluation measures?

## 1.4 General objective

To compare the out-of-sample performance of selected statistical time-series and machine-learning models for forecasting next-session trading volume and daily return variability for five U.S.-listed technology companies over the 2016–2026 study period.

## 1.5 Specific objectives

1. Examine and prepare daily OHLCV data for Apple, Amazon, Alphabet, Microsoft and NVIDIA.
2. Describe patterns in closing prices, trading volume, daily returns and return variability.
3. Evaluate naïve persistence, ARIMA and Random Forest for next-session trading-volume forecasts.
4. Evaluate squared-return persistence, GARCH(1,1) and Random Forest for next-session squared-return forecasts.
5. Compare forecast performance using MAE and RMSE, and use QLIKE as an additional measure for variance forecasts.
6. Examine differences in model performance across companies and evaluation measures.

## 1.6 Significance of the study

The study is expected to provide a structured comparison of selected forecasting approaches across five large technology companies. It can help clarify whether relatively simple statistical benchmarks remain competitive with a machine-learning model for the selected targets and sample period. It also provides a reproducible workflow for preparing daily market data, generating forecasts and comparing model errors.

The study does not aim to provide investment recommendations or to establish that one model will remain superior in future market conditions. Its contribution is limited to the defined companies, data, models, forecast horizon and evaluation period.

## 1.7 Scope of the study

The study covers five U.S.-listed technology companies: Apple (AAPL), Amazon (AMZN), Alphabet (GOOGL), Microsoft (MSFT) and NVIDIA (NVDA). It uses daily OHLCV data obtained from Stooq, currently covering 4 January 2016 to 30 October 2026, with 2,723 observations in each supplied company file.

The forecasting horizon is one trading session ahead. Trading volume and squared daily returns are the two forecasting targets. The study compares three models for each target, resulting in six model configurations. The analysis is quantitative and uses chronological training, validation and testing periods.

## 1.8 Limitations

The source files do not contain Adjusted Close. Close-to-close returns therefore do not represent dividend-adjusted total returns and may be affected by corporate actions. Squared daily returns are noisy proxies for conditional variance. The five-company sample does not represent the entire stock market. The selected models and one-session forecast horizon also limit the conclusions that can be drawn. Fractional volume values require confirmation against the source's data conventions.

---

# 2. Methodology

## 2.1 Research design and approach

The study uses a quantitative, comparative forecasting design. Historical daily observations are used to estimate forecasting models, and their forecasts are evaluated on observations that occur later in time. Each company is analysed separately so that differences in scale and time-series behaviour are not hidden by pooling the companies into a single series.

The comparison is designed around a one-trading-session-ahead forecast. All models for a given target and company must use the same test target dates wherever the model produces valid forecasts. Any failed model fit or missing forecast must be recorded and explained.

## 2.2 Data source and description

The data were downloaded from the Stooq historical-data database (https://stooq.com/db/h/). The repository contains one CSV file for each selected company.

| Company | Ticker | Rows in supplied file | First date | Last date |
|---|---|---:|---|---|
| Apple | AAPL | 2,723 | 2016-01-04 | 2026-10-30 |
| Amazon | AMZN | 2,723 | 2016-01-04 | 2026-10-30 |
| Alphabet | GOOGL | 2,723 | 2016-01-04 | 2026-10-30 |
| Microsoft | MSFT | 2,723 | 2016-01-04 | 2026-10-30 |
| NVIDIA | NVDA | 2,723 | 2016-01-04 | 2026-10-30 |
| **Total** | | **13,615** | | |

The supplied files contain Date, Open, High, Low, Close and Volume. They do not include Adjusted Close. The group must record the download date and verify the source's terms for academic use and redistribution before distributing the original CSV files outside the research group.

## 2.3 Data preprocessing and quality checks

The preparation workflow reads each ticker file, standardises the column names and date format, converts numeric fields, checks the required columns and sorts observations chronologically. The audit covers missing values, invalid dates, duplicate ticker-date records, non-positive prices and volume, high/low and OHLC consistency, out-of-order rows and fractional volume values.

Original files are retained unchanged. Invalid or incomplete records must be reported before any exclusion. Duplicate records must not be silently removed; they require an explicit resolution rule. Extreme observations must be investigated rather than automatically deleted.

The preliminary inspection recorded no missing required fields, duplicate dates, invalid dates, non-positive prices or volume, out-of-order rows, or OHLC containment violations. Fractional volume values were observed in AAPL, GOOGL and MSFT. These preliminary checks must be reproduced by the committed data-audit script before they are treated as final.

## 2.4 Feature engineering

For company (i) and trading session (t), the daily log return is calculated as:

[
r_{i,t}=lnleft(rac{Close_{i,t}}{Close_{i,t-1}}ight)
]

The squared daily return is:

[
v_{i,t}=r_{i,t}^{2}
]

Squared returns are used as an observable proxy for daily return variance. They are noisy and should not be described as the true conditional variance.

Trading volume is transformed as:

[
LV_{i,t}=ln(1+Volume_{i,t})
]

The logarithmic transformation reduces the effect of large differences in volume scale. Forecasts for volume are transformed back to the original scale before MAE and RMSE are calculated.

Lagged values at one, two and five sessions, together with rolling five- and twenty-session summaries, are used as candidate predictors. Rolling predictors are calculated using past observations only. A twenty-session rolling standard deviation of returns, annualised by multiplying by (sqrt{252}), is included in the descriptive analysis.

## 2.5 Forecasting models

### 2.5.1 Trading-volume models

**Naïve persistence.** The next-session volume forecast is the most recently observed volume:

[
widehat{Volume}_{t+1|t}=Volume_t
]

This provides a simple benchmark against which more complex models can be compared.

**ARIMA(1,d,1).** An autoregressive integrated moving-average model is fitted to log-transformed volume. The differencing choice (d) is guided by an Augmented Dickey–Fuller stationarity check on the training period. The model is updated in a rolling one-step-ahead procedure. Model convergence and forecast validity are recorded.

**Random Forest regression.** A Random Forest regressor uses lagged and rolling volume features. Candidate maximum tree depths are compared using validation-period MAE. The selected configuration is then refitted using the training and validation observations before producing test forecasts.

### 2.5.2 Return-variance-proxy models

**Squared-return persistence.** The forecast for the next squared return is the latest observed squared return:

[
widehat{v}_{t+1|t}=v_t
]

**GARCH(1,1).** The conditional variance is modelled using:

[
r_t=mu+epsilon_t,qquad epsilon_t=sigma_t z_t
]

[
sigma_t^2=omega+alphaepsilon_{t-1}^{2}+etasigma_{t-1}^{2}
]

where (omega>0), (alphageq0), (etageq0), and the fitted model is checked for convergence and admissible parameter estimates. The implementation scales returns by 100 during estimation and converts the forecast variance back to the original return-squared scale.

**Random Forest regression.** A Random Forest model uses lagged and rolling return-variance and volume features to forecast the next squared return. Candidate tree depths are selected on validation data. Forecasts are constrained to be non-negative because variance cannot be negative.

## 2.6 Experimental setup

The observations are sorted chronologically. For each company, the target dates are divided into:

- 70% training data;
- 15% validation data;
- 15% testing data.

No random shuffling is used. The validation set is used for model selection. The test set is reserved for final evaluation. Forecast predictors must contain only information available at the forecast origin. The exact date boundaries and row counts are saved in the run manifest.

The current implementation uses a rolling one-step forecast procedure for ARIMA and GARCH, with scheduled parameter refitting. The group must inspect the run manifest and model-failure records after execution.

## 2.7 Evaluation metrics

**Mean Absolute Error (MAE)**

[
MAE=rac{1}{n}sum_{t=1}^{n}|y_t-widehat{y}_t|
]

**Root Mean Squared Error (RMSE)**

[
RMSE=sqrt{rac{1}{n}sum_{t=1}^{n}(y_t-widehat{y}_t)^2}
]

**Coefficient of determination (R²)** is reported as supplementary information where meaningful. It is not used alone to choose the best forecasting model.

**QLIKE** is used for variance forecasts:

[
QLIKE=rac{1}{n}sum_{t=1}^{n}left(rac{y_t}{widehat{h}_t}-lnrac{y_t}{widehat{h}_t}-1ight)
]

where (y_t) is the squared-return proxy and (widehat{h}_t) is the positive variance forecast. Lower values indicate lower loss under this definition. Since squared returns are imperfect volatility proxies, forecast rankings must be interpreted cautiously (Patton, 2011).

## 2.8 Tools and environment

The analysis is implemented in Python. The repository specifies NumPy, pandas, Matplotlib, scikit-learn, statsmodels, arch and pytest. The final report must record the exact Python and package versions from the verified run manifest or environment output. The project is maintained at https://github.com/ceosurafel/Research-Project.

---

# 3. Results

> **Results chapter status: pending verified execution.** The tables below define the results that must be inserted after the experiment is run. They are not placeholders for estimated or invented values.

## 3.1 Data-quality results

Insert the generated `outputs/data_quality_report.json` findings here. Report row counts, missingness, duplicates, invalid values, OHLC checks, date ranges and fractional-volume observations for each company. Explain how every flagged issue was handled.

## 3.2 Exploratory data analysis

Insert and discuss the generated descriptive statistics, closing-price charts, trading-volume charts, return distributions, annualised rolling-volatility charts, return-correlation matrix and ADF test results.

| Required EDA output | Generated file |
|---|---|
| Descriptive statistics | `outputs/eda/descriptive_statistics.csv` |
| Return correlation | `outputs/eda/return_correlation.csv` |
| ADF results | `outputs/eda/adf_log_return.csv` |
| Company time-series and distribution charts | `outputs/eda/*.png` |

The narrative should describe visible patterns without claiming that a chart establishes causation.

## 3.3 Forecasting results

Insert the metrics generated from the saved test predictions. Each company and target must be represented. Report the number of forecasts used for each metric and any model failures.

| Company | Target | Model | MAE | RMSE | R² | QLIKE |
|---|---|---|---:|---:|---:|---:|
| AAPL | Volume | Persistence / ARIMA / Random Forest | Pending | Pending | Pending | N/A |
| AAPL | Variance proxy | Persistence / GARCH / Random Forest | Pending | Pending | Pending | Pending |
| AMZN | Volume | Persistence / ARIMA / Random Forest | Pending | Pending | Pending | N/A |
| AMZN | Variance proxy | Persistence / GARCH / Random Forest | Pending | Pending | Pending | Pending |
| GOOGL | Volume | Persistence / ARIMA / Random Forest | Pending | Pending | Pending | N/A |
| GOOGL | Variance proxy | Persistence / GARCH / Random Forest | Pending | Pending | Pending | Pending |
| MSFT | Volume | Persistence / ARIMA / Random Forest | Pending | Pending | Pending | N/A |
| MSFT | Variance proxy | Persistence / GARCH / Random Forest | Pending | Pending | Pending | Pending |
| NVDA | Volume | Persistence / ARIMA / Random Forest | Pending | Pending | Pending | N/A |
| NVDA | Variance proxy | Persistence / GARCH / Random Forest | Pending | Pending | Pending | Pending |

The final comparison must identify the best-performing model separately for each company and target, state which metric determines the ranking, and explain cases where MAE, RMSE and QLIKE rankings differ.

## 3.4 Error analysis

Use `outputs/error_analysis.csv` and the forecast diagnostic plots to examine mean forecast error, MAE, RMSE, the 95th percentile of absolute error and maximum absolute error. Discuss whether errors are concentrated in particular periods or extreme observations. Do not remove difficult test observations after seeing model performance.

## 3.5 Statistical comparison

If formal pairwise forecast-comparison tests are added, the group must specify the test, loss differential, assumptions and treatment of serial dependence. Do not claim that small numerical differences are statistically significant without a suitable test.

---

# 4. Discussion

This section must be completed after the results are available.

The discussion should answer the four research questions directly. It should compare the volume models separately from the variance-proxy models and distinguish results that are consistent across companies from results that are company-specific.

The interpretation of variance forecasts must acknowledge that squared returns are noisy proxies for latent variance. Patton (2011) explains that volatility forecast rankings can be affected by the choice of imperfect proxy and loss function. Therefore, QLIKE results should be reported with the exact definition used and discussed alongside the limitations of the proxy.

The discussion should compare the observed findings with the literature reviewed in Section 1 and the references. It should address the study's strengths, including a common forecast horizon and chronological evaluation, and its limitations, including the absence of Adjusted Close, possible corporate-action effects, fractional volume values, the five-company sample, model specification choices and the selected evaluation period.

No statement that one model is universally superior should be made. Conclusions should be limited to the companies, period, targets, features and model configurations tested.

---

# 5. Conclusion and Future Work

**To be completed after the results and discussion.** The conclusion should summarise the verified findings for each forecasting target, state whether each research objective was achieved, and explain the contribution without making claims beyond the experiment.

Possible future work may include using adjusted-price data, comparing additional volatility proxies, testing further forecasting horizons, evaluating additional statistical and machine-learning models, and examining whether findings remain stable across different market periods. These are possible extensions, not findings of the current study.

---

# 6. References

Bollerslev, T. (1986). Generalized autoregressive conditional heteroskedasticity. *Journal of Econometrics, 31*(3), 307–327. https://doi.org/10.1016/0304-4076(86)90063-1

Breiman, L. (2001). Random forests. *Machine Learning, 45*, 5–32. https://doi.org/10.1023/A:1010933404324

Campbell, J. Y., Grossman, S. J., & Wang, J. (1993). Trading volume and serial correlation in stock returns. *The Quarterly Journal of Economics, 108*(4), 905–939. https://doi.org/10.2307/2118454

Engle, R. F. (1982). Autoregressive conditional heteroscedasticity with estimates of the variance of United Kingdom inflation. *Econometrica, 50*(4), 987–1007. https://doi.org/10.2307/1912773

Karpoff, J. M. (1987). The relation between price changes and trading volume: A survey. *Journal of Financial and Quantitative Analysis, 22*(1), 109–126. https://doi.org/10.2307/2330874

Patton, A. J. (2011). Volatility forecast comparison using imperfect volatility proxies. *Journal of Econometrics, 160*(1), 246–256. https://doi.org/10.1016/j.jeconom.2010.03.034

Stooq. (n.d.). *Historical data*. https://stooq.com/db/h/ (Data source; retrieval date and applicable terms should be recorded by the group.)

---

# 7. Appendices

## Appendix A. Code repository

https://github.com/ceosurafel/Research-Project

## Appendix B. Data dictionary

See `docs/DATA_DICTIONARY.md` for source fields, derived variables and known data limitations.

## Appendix C. Forecasting protocol

See `docs/EXPERIMENT_PROTOCOL.md` for the proposed one-session-ahead model comparison, chronological split and evaluation definitions.

## Appendix D. Reproducibility outputs

The completed run should preserve:

- `outputs/data_quality_report.json`
- `outputs/clean_ohlcv.csv`
- `outputs/engineered_features.csv`
- `outputs/predictions.csv`
- `outputs/metrics.csv`
- `outputs/error_analysis.csv`
- `outputs/run_manifest.json`
- EDA and forecast-diagnostic figures

## Appendix E. Model settings

The current Random Forest implementation compares maximum depths of 3, 5, 8 and unrestricted depth, with 250 trees, a minimum leaf size of 3 and random seed 42. ARIMA uses order (1,d,1), where d is selected using the training-period stationarity diagnostic. GARCH uses a Gaussian GARCH(1,1) specification. The actual fitted settings, warnings and convergence information must be retained from the verified run.
