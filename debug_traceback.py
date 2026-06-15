import pandas as pd
import yfinance as yf
import traceback
from data.ingestion import get_ticker_data

symbol = "AAPL"
print(f"--- Deep Traceback Diagnostic for {symbol} ---")
try:
    data = get_ticker_data(symbol)
except Exception:
    traceback.print_exc()
