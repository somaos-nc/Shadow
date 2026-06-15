import pandas as pd
from data.ingestion import get_ticker_data
from core.dasn import calculate_h_from_fundamentals
from core.fisher_coherence import calculate_omega_metrics

symbol = "AAPL"
print(f"--- Diagnostic for {symbol} ---")

data = get_ticker_data(symbol)
fundamentals = data['fundamentals']
prices = data['prices']

print(f"Fundamentals: {fundamentals}")
print(f"Last Price: {prices['Close'].iloc[-1]}")
print(f"Price Mean: {prices['Close'].mean()}")

h = calculate_h_from_fundamentals(fundamentals)
omega_metrics = calculate_omega_metrics(h)

print(f"H Score: {h}")
print(f"Omega Score: {omega_metrics['omega_score']}")

# Check fundamental dates
ticker = __import__('yfinance').Ticker(symbol)
print(f"Balance Sheet Index: {ticker.quarterly_balance_sheet.columns}")
