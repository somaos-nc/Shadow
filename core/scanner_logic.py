import pandas as pd
from data.ingestion import get_ticker_data
from core.dasn import calculate_h_from_fundamentals
from core.fisher_coherence import calculate_omega_metrics


def run_batch_scan(tickers: list) -> pd.DataFrame:
    """
    Scans multiple tickers and returns a DataFrame of structural health.

    Args:
        tickers (list): List of ticker symbols to scan.

    Returns:
        pd.DataFrame: Results including Omega, H, and Signature.
    """
    results = []

    for ticker in tickers:
        try:
            # 1. Ingestion
            data = get_ticker_data(ticker)
            prices = data['prices']
            fundamentals = data['fundamentals']

            # 2. Processing
            h = calculate_h_from_fundamentals(fundamentals)
            omega_metrics = calculate_omega_metrics(h)
            omega = omega_metrics['omega_score']

            # 3. Identify Signature
            current_price = prices['Close'].iloc[-1]
            avg_price = prices['Close'].mean()

            signature = "Neutral"
            if h < 0.3 and current_price < avg_price:
                signature = "Adaptive"
            elif h > 0.6 and current_price > (avg_price * 1.2):
                signature = "Bubble"

            results.append({
                "Ticker": ticker,
                "Status": "Success",
                "Price": round(current_price, 2),
                "Omega": round(omega, 2),
                "H_Score": round(h, 3),
                "Signature": signature
            })

        except Exception as e:
            results.append({
                "Ticker": ticker,
                "Status": "Error",
                "Price": 0.0,
                "Omega": 0.0,
                "H_Score": 1.0,  # Assume high disruption on failure
                "Signature": f"Error: {str(e)}"
            })

    return pd.DataFrame(results)
