# Literature Review and Evidence Notes

This document records the main academic sources used to frame the study. It is a starting synthesis, not a claim that the literature search is exhaustive. The group should extend it through the university library and document its search terms, databases and inclusion criteria.

## 1. Trading volume and return behaviour

Karpoff (1987) surveyed research on the relationship between price changes and trading volume. The review identifies a positive relationship between volume and the magnitude of price changes in equity markets and discusses theoretical explanations for the price–volume relationship. This supports examining volume as a meaningful financial time series and motivates analysing it alongside return behaviour.

Campbell, Grossman and Wang (1993) studied trading volume and serial correlation in stock returns. Their work links trading activity with return autocorrelation and provides a theoretical explanation based on market makers accommodating liquidity-related order flow. It reinforces the point that trading volume and return dynamics may interact, although the present study's forecasting design does not claim to identify causal effects.

## 2. Statistical modelling of conditional variance

Engle (1982) introduced the ARCH model, in which current conditional variance depends on past squared innovations. This approach provides a formal way to represent time-varying volatility rather than assuming constant variance.

Bollerslev (1986) generalised ARCH by including lagged conditional variance in the variance equation. The GARCH framework is widely used because it can represent persistent volatility dynamics with a relatively parsimonious specification. The current study uses GARCH(1,1) as a statistical benchmark for one-session-ahead conditional variance forecasting.

## 3. Machine learning with Random Forest

Breiman (2001) introduced Random Forests as an ensemble of tree predictors built using randomised samples and feature selection. The method can be used for regression and can represent nonlinear relationships. In this study, Random Forest is included as a machine-learning comparator. Its performance must be established from the held-out test data rather than assumed from its flexibility.

## 4. Evaluating volatility forecasts with imperfect proxies

The true conditional variance is not directly observed. Squared returns are commonly used as a proxy, but they are noisy. Patton (2011) shows that forecast-comparison results can depend on the loss function when an imperfect volatility proxy is used. This is particularly important for the present study because the target is squared daily return while GARCH produces a conditional variance forecast. The study therefore reports QLIKE, defines the exact implementation, and interprets model rankings with caution.

## 5. Summary of relevance to this study

| Source | Main contribution relevant to the study | How it informs this research |
|---|---|---|
| Karpoff (1987) | Survey of the price–volume relationship | Motivates trading volume as a meaningful target |
| Campbell et al. (1993) | Examines volume and return serial correlation | Provides context for studying volume and return dynamics together |
| Engle (1982) | Introduces ARCH conditional variance modelling | Foundation for conditional volatility modelling |
| Bollerslev (1986) | Extends ARCH to GARCH | Supports the GARCH(1,1) comparison |
| Breiman (2001) | Develops Random Forest | Supports the machine-learning regression comparator |
| Patton (2011) | Studies forecast comparison with imperfect volatility proxies | Motivates caution when evaluating variance forecasts against squared returns |

## 6. Research gap and positioning

The sources above establish the importance of price–volume relationships, conditional variance modelling, nonlinear ensemble methods and careful volatility forecast evaluation. They do not, by themselves, prove that no previous study has compared these exact methods for these exact five companies and dates. The group should not claim that this combination is unprecedented without a broader and documented search.

The defensible positioning at this stage is a focused empirical comparison: apply a common one-session-ahead, chronological evaluation procedure to five selected technology-company series, compare persistence and ARIMA with Random Forest for volume, and compare squared-return persistence and GARCH with Random Forest for the squared-return proxy. The contribution will be the reproducible, company-by-company evidence produced by this design.

## References

Bollerslev, T. (1986). Generalized autoregressive conditional heteroskedasticity. *Journal of Econometrics, 31*(3), 307–327. https://doi.org/10.1016/0304-4076(86)90063-1

Breiman, L. (2001). Random forests. *Machine Learning, 45*, 5–32. https://doi.org/10.1023/A:1010933404324

Campbell, J. Y., Grossman, S. J., & Wang, J. (1993). Trading volume and serial correlation in stock returns. *The Quarterly Journal of Economics, 108*(4), 905–939. https://doi.org/10.2307/2118454

Engle, R. F. (1982). Autoregressive conditional heteroscedasticity with estimates of the variance of United Kingdom inflation. *Econometrica, 50*(4), 987–1007. https://doi.org/10.2307/1912773

Karpoff, J. M. (1987). The relation between price changes and trading volume: A survey. *Journal of Financial and Quantitative Analysis, 22*(1), 109–126. https://doi.org/10.2307/2330874

Patton, A. J. (2011). Volatility forecast comparison using imperfect volatility proxies. *Journal of Econometrics, 160*(1), 246–256. https://doi.org/10.1016/j.jeconom.2010.03.034
