# STEP 1: Import library
import yfinance as yf

# STEP 2: Download hourly data for a SINGLE stock (TSLA)
single_stock_data = yf.download(
    tickers="TSLA",
    period="1mo",
    interval="1h"
)

# STEP 3: Inspect the first few rows
print("TSLA Data (Single Stock):")
print(single_stock_data.head())


# STEP 4: Download hourly data for MULTIPLE stocks
multi_stock_data = yf.download(
    tickers=["TSLA", "AMZN", "LMT"],
    period="1mo",
    interval="1h"
)

# STEP 5: Inspect the first few rows
print("\nMultiple Stocks Data:")
print(multi_stock_data.head())


# STEP 6: Access CLOSE prices of TSLA only
tsla_close = multi_stock_data["Close"]["TSLA"]
print("\nTSLA Close Prices:")
print(tsla_close.head())

# STEP 7: Access ALL OHLCV data for AMZN
amzn_data = multi_stock_data.xs("AMZN", level=1, axis=1)
print("\nAMZN Full Data:")
print(amzn_data.head())