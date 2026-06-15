import yfinance as yf
import pandas as pd


def get_ticker_data(symbol: str) -> dict:
    """
    Fetches and processes ticker data from yfinance.

    Args:
        symbol (str): Ticker symbol (e.g., 'AAPL').

    Returns:
        dict: Processed prices and fundamentals.
    """
    ticker = yf.Ticker(symbol)

    # 1. Price History
    prices = ticker.history(period="1y")

    # 2. Fundamentals
    # yf returns columns newest -> oldest.
    # Transpose makes index newest -> oldest.
    bs = ticker.quarterly_balance_sheet.T
    cf = ticker.quarterly_cashflow.T
    income = ticker.quarterly_financials.T

    # 3. Calculate Quarterly Metrics
    # We use .get() to avoid KeyErrors if a metric is missing.

    # Debt to Equity
    debt = bs.get('Total Debt', pd.Series(0.0, index=bs.index))
    equity = bs.get('Stockholders Equity', pd.Series(1.0, index=bs.index))
    de_ratio = (debt / equity).fillna(0.0)

    # Free Cash Flow (OCF + CapEx)
    ocf = cf.get('Operating Cash Flow', pd.Series(0.0, index=cf.index))
    capex = cf.get('Capital Expenditure', pd.Series(0.0, index=cf.index))
    fcf = (ocf + capex).fillna(0.0)

    # R&D to Revenue Ratio
    rd = income.get(
        'Research And Development', pd.Series(0.0, index=income.index)
    )
    rev = income.get('Total Revenue', pd.Series(1.0, index=income.index))
    rd_rev_ratio = (rd / rev).fillna(0.0)

    # 4. Extract Instability Vectors (Variances/Changes)
    # Variance calculated across the last 4-8 quarters.
    # We use Coefficient of Variation (std / mean) for better scaling
    # across different market caps.

    de_var = float(de_ratio.std() / (de_ratio.mean() + 1e-6)) \
        if len(de_ratio) > 1 else 0.0

    # CRITICAL FIX: Ensure we are using Coefficient of Variation
    # and not raw variance for Free Cash Flow.
    fcf_var = float(fcf.std() / (abs(fcf.mean()) + 1e-6)) \
        if len(fcf) > 1 else 0.0

    fundamentals = {
        'debt_equity_variance': de_var,
        'fcf_variance': fcf_var,
        'rd_revenue_ratio_change': 0.0
    }

    if len(rd_rev_ratio) > 1:
        # Index is newest -> oldest.
        # Most recent ratio [0] - previous ratio [1]
        change = rd_rev_ratio.iloc[0] - rd_rev_ratio.iloc[1]
        fundamentals['rd_revenue_ratio_change'] = float(change)

    return {
        'prices': prices,
        'fundamentals': fundamentals
    }
