# Data Dictionary

## Raw daily OHLCV fields
| Field | Type / unit | Meaning | Validation |
|---|---|---|---|
| ticker | string | AAPL, AMZN, GOOGL, MSFT, NVDA | Must be one of the study symbols |
| date | date | Trading session date | Parseable; unique within ticker; chronological |
| open | numeric, USD/share | Opening price | Positive and finite |
| high | numeric, USD/share | Session high | Positive and >= open, low, close |
| low | numeric, USD/share | Session low | Positive and <= open, high, close |
| close | numeric, USD/share | Closing price | Positive and finite |
| volume | numeric, shares | Shares traded in session | Non-negative/positive policy stated and checked |

The documented source is Stooq daily historical data. Confirm exact CSV headers and units against downloaded files before finalizing import mapping. The source snapshot is documented as not containing Adjusted Close.

## Company mapping
| Ticker | Company |
|---|---|
| AAPL | Apple |
| AMZN | Amazon |
| GOOGL | Alphabet |
| MSFT | Microsoft |
| NVDA | NVIDIA |

## Derived variables
| Variable | Definition | Notes |
|---|---|---|
| log_return | ln(close_t / close_t-1) | First row per ticker undefined; not dividend adjusted |
| abs_return | abs(log_return) | Magnitude of daily price movement |
| squared_return | log_return² | Noisy proxy for return variance |
| log_volume | ln(1 + volume) | Modeling transform; inverse with exp(x)-1 |
| range_ratio | (high - low) / close | Intraday range scaled by close |
| rolling_volatility_20 | sqrt(252) × rolling standard deviation of 20 daily log returns | Trailing window; annualized |
| lagged_volume_k | volume shifted by k sessions | No future observations |
| rolling_volume_mean_k | Trailing mean over k sessions | Only observations up to forecast origin |

## Data caveats
- Reported row counts and date range require a fresh audit against the actual files.
- Without Adjusted Close, returns are not dividend-adjusted total returns.
- Do not silently remove outliers. Flag, investigate, document, and justify treatment.
- Do not redistribute raw source files publicly until source terms have been reviewed.
