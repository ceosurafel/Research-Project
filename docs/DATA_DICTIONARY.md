# Data dictionary

This document explains the fields in the supplied stock files and the variables planned for the analysis.

## Fields in the original CSV files

| Field | Meaning | Unit or format |
|---|---|---|
| Date | Trading session date | Date |
| Open | First reported price for the session | USD per share |
| High | Highest reported price for the session | USD per share |
| Low | Lowest reported price for the session | USD per share |
| Close | Last reported price for the session | USD per share |
| Volume | Reported trading volume | Source-reported volume |

The ticker is identified by the file name: AAPL, AMZN, GOOGL, MSFT or NVDA.

## Variables planned for analysis

| Variable | How it is calculated | Why it is used |
|---|---|---|
| Daily log return | ln(Close today / Close previous session) | Measures the daily price change |
| Absolute return | Absolute value of the daily log return | Measures the size of the price movement |
| Squared return | Daily log return squared | Provides a noisy proxy for return variance |
| Log volume | ln(1 + Volume) | Reduces the scale of volume for model fitting |
| 20-session rolling volatility | Standard deviation of the previous 20 daily returns, multiplied by √252 | Summarises recent annualised return variability |
| Lagged volume | Earlier session's volume | Provides historical information for forecasting |
| Rolling volume average | Average volume over the previous 5 or 20 sessions | Summarises recent trading activity |

The first return for each company cannot be calculated because there is no previous session in the file. Rolling measures also need enough earlier observations before they can be calculated.

## Company names

| Ticker | Company |
|---|---|
| AAPL | Apple |
| AMZN | Amazon |
| GOOGL | Alphabet |
| MSFT | Microsoft |
| NVDA | NVIDIA |

## Data limitations to keep in mind

The supplied files do not include Adjusted Close. Returns calculated from Close are therefore not dividend-adjusted total returns. Some volume entries in AAPL, GOOGL and MSFT contain decimal fractions; the group needs to confirm the source convention before treating them as whole-share counts.

Unusual observations should be investigated and documented. They should not be removed automatically just because they look extreme.
