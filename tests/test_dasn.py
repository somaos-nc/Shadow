import pytest
from core.dasn import calculate_h_from_fundamentals


def test_dasn_healthy_company():
    """Test a stable company with low volatility/debt acceleration."""
    metrics = {
        'debt_equity_variance': 0.05,
        'fcf_variance': 0.1,
        'rd_revenue_ratio_change': 0.02
    }
    h = calculate_h_from_fundamentals(metrics)

    # Healthy company should have low H (near 0)
    assert h < 0.2
    assert h >= 0.0


def test_dasn_unstable_company():
    """Test unstable company with high debt and negative R&D."""
    metrics = {
        'debt_equity_variance': 2.5,
        'fcf_variance': 3.0,
        # Significant drop in R&D
        'rd_revenue_ratio_change': -0.5
    }
    h = calculate_h_from_fundamentals(metrics)

    # With alpha=0.1, instability results in moderate disruption
    # (1 - e^-(0.1 * (2.5+3.0+0.5))) = 1 - e^-0.6 = 0.45
    assert h > 0.4
    assert h < 0.6


def test_dasn_extreme_failure():
    """Test a company in catastrophic structural failure."""
    metrics = {
        'debt_equity_variance': 10.0,
        'fcf_variance': 10.0,
        'rd_revenue_ratio_change': -2.0
    }
    h = calculate_h_from_fundamentals(metrics)

    # Extreme failure with alpha 0.1
    # (1 - e^-(0.1 * (10+10+2))) = 1 - e^-2.2 = 0.889
    assert pytest.approx(h, 0.01) == 0.889


def test_dasn_missing_metrics():
    """Ensure it handles missing metrics gracefully."""
    with pytest.raises(ValueError):
        calculate_h_from_fundamentals({})
