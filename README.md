# Financial Analytics CCA — Roll No. 12

## Assigned instruments
- Equities: BAJFINANCE, TATAMOTORS (Yahoo symbol TMPV.NS), DIVISLAB, PIDILITIND, DLF
- Benchmark: NIFTY 50 (`^NSEI`, stored as `NIFTY50`)
- Crypto: Bitcoin (`BTC-USD`, stored as `BITCOIN`)
- Date window: 2022-11-01 to 2025-10-31 (yfinance end date is exclusive)

## Files
- `Python_Code/Financial_Analytics_R12_Colab.ipynb`: data collection, CSV export, charts, portfolio optimisation and supporting Python analysis. Includes a Snowflake upload cell; credentials are prompted at runtime and are not stored in the notebook.
- `Snowflake_SQL/Financial_Analytics_R12_Complete.sql`: Snowflake setup, data-quality checks, cleaning, returns, descriptive statistics, correlations, VaR, credit expected loss, covariance, beta, rolling volatility, anomaly detection and Bitcoin statistics.
- Existing repository scripts: `Python_Code/PartA_DataCollection.py`, `Python_Code/PartH_Conclusion.py`, `Snowflake_SQL/PartA_Setup.sql`.

## Run order
1. Open the notebook in Google Colab and run cells from top to bottom.
2. Download `all_prices.csv`; this is the raw seven-instrument file required by the assignment.
3. Create the Snowflake warehouse/database/schema and upload the CSV into `FA_DB.MARKET.RAW_PRICES` using the notebook upload cell.
4. Run the complete SQL worksheet in Snowsight in order.
5. Use Python for charts and constrained portfolio optimisation; use Snowflake SQL outputs for warehouse analytics.

## Expected row-count checks
The report states 742 rows for each of the five equities and NIFTY50, plus 1,096 daily BTC rows (5,548 total). Confirm these counts against the live CSV output before submission; they are validation targets, not a substitute for checking the downloaded file.

Never commit Snowflake passwords, account secrets, API keys or private credentials.
