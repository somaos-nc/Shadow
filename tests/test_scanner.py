import pandas as pd
from unittest.mock import patch
from core.scanner_logic import run_batch_scan


@patch('data.ingestion.get_ticker_data')
def test_run_batch_scan_success(mock_get_data):
    """Test batch scan with valid tickers."""
    # Mock data for a stable company
    mock_get_data.return_value = {
        'prices': pd.DataFrame({'Close': [100.0, 105.0]}, index=[0, 1]),
        'fundamentals': {
            'debt_equity_variance': 0.05,
            'fcf_variance': 0.1,
            'rd_revenue_ratio_change': 0.01
        }
    }

    results_df = run_batch_scan(["AAPL", "MSFT"])

    assert len(results_df) == 2
    assert "AAPL" in results_df['Ticker'].values
    assert "MSFT" in results_df['Ticker'].values
    assert "Omega" in results_df.columns
    assert "Signature" in results_df.columns


@patch('data.ingestion.get_ticker_data')
def test_run_batch_scan_with_errors(mock_get_data):
    """Test batch scan handling an invalid ticker."""
    def side_effect(ticker):
        if ticker == "INVALID":
            raise ValueError("Ticker not found")
        return {
            'prices': pd.DataFrame({'Close': [100.0]}, index=[0]),
            'fundamentals': {
                'debt_equity_variance': 0.0,
                'fcf_variance': 0.0,
                'rd_revenue_ratio_change': 0.0
            }
        }
    mock_get_data.side_effect = side_effect

    results_df = run_batch_scan(["AAPL", "INVALID"])

    # Should still return AAPL and a record for INVALID with error info
    assert len(results_df) == 2
    status = results_df[results_df['Ticker'] == "INVALID"]['Status'].iloc[0]
    assert status == "Error"
