# About the data files

The study uses daily historical data for five companies: AAPL, AMZN, GOOGL, MSFT and NVDA. The files were downloaded from [Stooq's historical data database](https://stooq.com/db/h/).

The five CSV files are stored in the repository-level `raw/` folder. Each file is expected to contain Date, Open, High, Low, Close and Volume columns.

Please keep the original files unchanged. The analysis script records file hashes and basic data checks when it is run. The group should also record when the files were downloaded and confirm the source's terms before redistributing the data outside the research group.

The supplied files currently contain 2,723 rows per company, covering 4 January 2016 to 30 October 2026. These figures should be checked again when the complete preparation pipeline is run.

One point still needs clarification: some AAPL, GOOGL and MSFT volume entries contain decimal fractions. The group should establish whether this comes from the source's adjustment or export convention before interpreting volume as whole shares.

The files do not contain Adjusted Close, so returns calculated from Close are not dividend-adjusted total returns.
