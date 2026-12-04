# About the data files

The study uses daily historical data for five companies: AAPL, AMZN, GOOGL, MSFT and NVDA. The files were downloaded from [Stooq's historical data database](https://stooq.com/db/h/).

The five original CSV files are stored in this folder's `raw/` subfolder. Each file contains Date, Open, High, Low, Close and Volume fields.

- `raw/AAPL.csv` — Apple
- `raw/AMZN.csv` — Amazon
- `raw/GOOGL.csv` — Alphabet
- `raw/MSFT.csv` — Microsoft
- `raw/NVDA.csv` — NVIDIA

Please keep the original files unchanged. Record the download date and confirm the source's terms before redistributing the data outside the research group.

The supplied files currently contain 2,723 rows per company, covering 4 January 2016 to 30 October 2026. These figures should be checked again when the complete preparation pipeline is run.

Some AAPL, GOOGL and MSFT volume entries contain decimal fractions. The group needs to establish the source's adjustment or export convention before interpreting these values as whole-share counts.

The files do not contain Adjusted Close, so returns calculated from Close are not dividend-adjusted total returns.
