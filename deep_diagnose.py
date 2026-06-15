import pandas as pd
import numpy as np
from data.ingestion import get_ticker_data
from core.dasn import calculate_h_from_fundamentals

symbol = "AAPL"
print(f"--- Deep Diagnostic for {symbol} ---")

data = get_ticker_data(symbol)
fundamentals = data['fundamentals']

print(f"Processed Fundamentals: {fundamentals}")

# Break down the calculation in DASN
z_debt = fundamentals['debt_equity_variance']
z_cashflow = fundamentals['fcf_variance']
z_innovation = -fundamentals['rd_revenue_ratio_change']

print(f"Z_debt: {z_debt}")
print(f"Z_cashflow: {z_cashflow}")
print(f"Z_innovation: {z_innovation}")

z_org = z_debt + z_cashflow + z_innovation
print(f"Composite Z_org: {z_org}")

alpha = 0.1
h = 1.0 - np.exp(-alpha * max(0, z_org))
print(f"Calculated H: {h}")

# Check raw fundamentals from yfinance
ticker = __import__('yfinance').Ticker(symbol)
bs = ticker.quarterly_balance_sheet.T
cf = ticker.quarterly_cashflow.T
income = ticker.quarterly_financials.T

print("\n--- Raw Data Snapshots ---")
print("Debt to Equity Ratio History:")
debt = bs.get('Total Debt', pd.Series(0.0, index=bs.index))
equity = bs.get('Stockholders Equity', pd.Series(1.0, index=bs.index))
de_ratio = (debt / equity)
print(de_ratio)

print("\nFree Cash Flow History:")
ocf = cf.get('Operating Cash Flow', pd.Series(0.0, index=cf.index))
capex = cf.get('Capital Expenditure', pd.Series(0.0, index=cf.index))
fcf = (ocf + capex)
print(fcf)
