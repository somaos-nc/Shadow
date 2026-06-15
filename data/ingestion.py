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
    if prices.empty:
        raise ValueError(f"No price data found for {symbol}")

    # 2. Fundamentals
    # yf returns columns newest -> oldest.
    bs = ticker.quarterly_balance_sheet.T
    cf = ticker.quarterly_cashflow.T
    income = ticker.quarterly_financials.T

    if bs.empty or cf.empty or income.empty:
        return {
            'prices': prices,
            'fundamental_history': pd.DataFrame(
                columns=['debt_equity_variance', 'fcf_variance',
                         'rd_revenue_ratio_change']
            )
        }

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
    history = []

    # We iterate through the dates in de_ratio (the primary index)
    dates = de_ratio.index
    n_dates = len(dates)

    for i in range(n_dates):
        current_date = dates[i]

        # Rolling window for variance (up to 4 points)
        window_de = de_ratio.iloc[i:min(i + 4, n_dates)]
        window_fcf = fcf.iloc[i:min(i + 4, n_dates)]

        # Instability Vectors
        if len(window_de) > 1:
            de_var = float(window_de.std() / (window_de.mean() + 1e-6))
        else:
            de_var = 0.0

        if len(window_fcf) > 1:
            fcf_var = float(window_fcf.std() / (abs(window_fcf.mean()) + 1e-6))
        else:
            fcf_var = 0.0

        # Innovation change (current - previous in chronological time)
        innovation_change = 0.0
        # Check if i and i+1 are within bounds of rd_rev_ratio
        if i < len(rd_rev_ratio) and (i + 1) < len(rd_rev_ratio):
            innovation_change = float(
                rd_rev_ratio.iloc[i] - rd_rev_ratio.iloc[i + 1]
            )

        history.append({
            'date': current_date,
            'debt_equity_variance': de_var,
            'fcf_variance': fcf_var,
            'rd_revenue_ratio_change': innovation_change
        })

    # Convert to DataFrame
    if not history:
        df_history = pd.DataFrame(
            columns=['debt_equity_variance', 'fcf_variance',
                     'rd_revenue_ratio_change']
        )
    else:
        df_history = pd.DataFrame(history).set_index('date')

    return {
        'prices': prices,
        'fundamental_history': df_history
    }
