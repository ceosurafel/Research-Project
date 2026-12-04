# Raw dataset placement

Place AAPL.csv, AMZN.csv, GOOGL.csv, MSFT.csv, and NVDA.csv in the repository-level raw/ folder. Expected columns: Date, Open, High, Low, Close, Volume. Column matching is case-insensitive; common datetime and vol aliases are accepted.

Keep raw files unchanged. Do not commit them until Stooq redistribution terms have been checked. Record retrieval date and source URL in provenance notes. The pipeline writes SHA-256 hashes, file sizes, row counts, date ranges, and data-quality checks to its output manifest/report.

Previously reported 2,723 rows per ticker and 2016-01-04–2026-10-30 date range are provisional and are independently checked against the supplied CSV files.
