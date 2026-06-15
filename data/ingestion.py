import yfinance as yf
import pandas as pd


def get_ticker_data(symbol: str) -> dict:
    """
    Fetches and processes historical ticker data from yfinance.

    Args:
        symbol (str): Ticker symbol (e.g., 'AAPL').

    Returns:
        dict: Processed prices and historical fundamental metrics.
    """
    ticker = yf.Ticker(symbol)

    # 1. Price History
    prices = ticker.history(period="2y")

    # 2. Fundamentals
    # yf returns columns newest -> oldest.
    bs = ticker.quarterly_balance_sheet.T
    cf = ticker.quarterly_cashflow.T
    income = ticker.quarterly_financials.T

    # 3. Calculate Quarterly Metrics for each point in time
    # Debt to Equity
    debt = bs.get('Total Debt', pd.Series(0.0, index=bs.index))
    equity = bs.get('Stockholders Equity', pd.Series(1.0, index=bs.index))
    de_ratio = (debt / equity).fillna(0.0)

    # Free Cash Flow
    ocf = cf.get('Operating Cash Flow', pd.Series(0.0, index=cf.index))
    capex = cf.get('Capital Expenditure', pd.Series(0.0, index=cf.index))
    fcf = (ocf + capex).fillna(0.0)

    # R&D to Revenue Ratio
    rd = income.get(
        'Research And Development', pd.Series(0.0, index=income.index)
    )
    rev = income.get('Total Revenue', pd.Series(1.0, index=income.index))
    rd_rev_ratio = (rd / rev).fillna(0.0)

    # 4. Generate Time Series of H and Omega
    # We iterate through available quarters to build a history
    history = []

    # We need at least 2 quarters to calculate variance/change
    for i in range(len(de_ratio) - 1):
        # We look 'back' from this quarter to get variance
        window_de = de_ratio.iloc[i:i+4]
        window_fcf = fcf.iloc[i:i+4]

        # Instability Vectors
        de_var = float(window_de.std() / (window_de.mean() + 1e-6)) \
            if len(window_de) > 1 else 0.0
        fcf_var = float(window_fcf.std() / (abs(window_fcf.mean()) + 1e-6)) \
            if len(window_fcf) > 1 else 0.0

        # Innovation change
        innovation_change = float(
            rd_rev_ratio.iloc[i] - rd_rev_ratio.iloc[i + 1]
        )

        history.append({
            'date': de_ratio.index[i],
            'debt_equity_variance': de_var,
            'fcf_variance': fcf_var,
            'rd_revenue_ratio_change': innovation_change
        })

    return {
        'prices': prices,
        'fundamental_history': pd.DataFrame(history).set_index('date')
    }
