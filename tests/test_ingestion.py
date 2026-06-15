import pandas as pd
from unittest.mock import patch
from data.ingestion import get_ticker_data


@patch('yfinance.Ticker')
def test_get_ticker_data_structure(mock_ticker):
    """Test that ingestion returns formatted price/fundamental data."""
    # 1. Setup Mock Prices
    mock_history = pd.DataFrame({
        'Close': [150.0, 155.0, 160.0]
    }, index=pd.to_datetime(['2024-01-01', '2024-01-02', '2024-01-03']))
    mock_ticker.return_value.history.return_value = mock_history

    # 2. Setup Mock Fundamentals
    # We need quarterly data for Debt, Equity, FCF, R&D, Revenue
    mock_ticker.return_value.quarterly_balance_sheet = pd.DataFrame({
        '2023-12-31': [1000, 500],
        '2023-09-30': [900, 450]
    }, index=['Total Debt', 'Stockholders Equity'])

    mock_ticker.return_value.quarterly_cashflow = pd.DataFrame({
        '2023-12-31': [200, -50],
        '2023-09-30': [180, -45]
    }, index=['Operating Cash Flow', 'Capital Expenditure'])

    mock_ticker.return_value.quarterly_financials = pd.DataFrame({
        '2023-12-31': [1000, 100],
        '2023-09-30': [900, 95]
    }, index=['Total Revenue', 'Research And Development'])

    data = get_ticker_data("AAPL")

    assert 'prices' in data
    assert 'fundamental_history' in data
    assert isinstance(data['prices'], pd.DataFrame)
    
    latest_metrics = data['fundamental_history'].iloc[0]
    assert 'debt_equity_variance' in latest_metrics
    assert 'fcf_variance' in latest_metrics
    assert 'rd_revenue_ratio_change' in latest_metrics
