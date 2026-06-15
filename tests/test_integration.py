import pandas as pd
from unittest.mock import patch
from data.ingestion import get_ticker_data
from core.dasn import calculate_h_from_fundamentals
from core.fisher_coherence import calculate_omega_metrics


@patch('yfinance.Ticker')
def test_full_pipeline_integration(mock_ticker):
    """Test the complete flow from ingestion to Omega calculation."""
    # 1. Setup Mock yfinance response
    mock_history = pd.DataFrame({
        'Close': [100.0] * 30
    }, index=pd.date_range('2024-01-01', periods=30))
    mock_ticker.return_value.history.return_value = mock_history

    # Fundamentals: Stable company (Need at least 2 quarters)
    mock_ticker.return_value.quarterly_balance_sheet = pd.DataFrame({
        '2023-12-31': [1000, 1000],
        '2023-09-30': [1000, 1000]
    }, index=['Total Debt', 'Stockholders Equity'])

    mock_ticker.return_value.quarterly_cashflow = pd.DataFrame({
        '2023-12-31': [100, -10],
        '2023-09-30': [100, -10]
    }, index=['Operating Cash Flow', 'Capital Expenditure'])

    mock_ticker.return_value.quarterly_financials = pd.DataFrame({
        '2023-12-31': [1000, 200],
        '2023-09-30': [1000, 200]
    }, index=['Total Revenue', 'Research And Development'])

    # 2. Run Pipeline
    ticker_data = get_ticker_data("STABLE")
    
    # Get latest from history
    latest_fundamentals = ticker_data['fundamental_history'].iloc[0].to_dict()
    h = calculate_h_from_fundamentals(latest_fundamentals)
    omega_metrics = calculate_omega_metrics(h)

    # 3. Assertions
    # Stable company should have Omega near 100
    assert h < 0.1
    assert omega_metrics['omega_score'] > 90.0
