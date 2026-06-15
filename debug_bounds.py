import pandas as pd
import yfinance as yf
from data.ingestion import get_ticker_data

symbols = ["AAPL", "RDDT", "INVALID_TICKER"]

for symbol in symbols:
    print(f"\n--- Testing {symbol} ---")
    try:
        data = get_ticker_data(symbol)
        print(f"Prices shape: {data['prices'].shape}")
        print(f"Fundamental history len: {len(data['fundamental_history'])}")
        if not data['fundamental_history'].empty:
            print(f"Latest metrics:\n{data['fundamental_history'].iloc[0]}")
    except Exception as e:
        print(f"Caught expected/unexpected error: {type(e).__name__}: {e}")

# Check specific failure point: RDDT (Recent IPO)
print("\n--- Investigating RDDT Fundamentals ---")
rddt = yf.Ticker("RDDT")
bs = rddt.quarterly_balance_sheet
print(f"Quarterly BS Columns: {bs.columns if not bs.empty else 'EMPTY'}")
