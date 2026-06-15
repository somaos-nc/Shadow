import pytest
from core.fisher_coherence import calculate_omega_metrics


def test_fisher_coherence_ideal_state():
    """Test metrics when H=0 (Ideal state, no disruption)."""
    h = 0.0
    metrics = calculate_omega_metrics(h)

    assert metrics['F_Q'] == 4.0
    assert metrics['F_C'] == 4.0
    assert metrics['coherence_score'] == 100.0
    assert metrics['omega_score'] == 100.0


def test_fisher_coherence_max_disruption():
    """Test metrics when H=1 (Maximum disruption)."""
    h = 1.0
    metrics = calculate_omega_metrics(h)

    # Omega should be exactly 0 if H=1
    assert metrics['omega_score'] == 0.0
    # FC = 4 * e^-2
    assert pytest.approx(metrics['F_C'], 0.001) == 0.5413


def test_fisher_coherence_mid_point():
    """Test metrics at a mid-point H=0.5."""
    h = 0.5
    metrics = calculate_omega_metrics(h)

    # C = 100 * (1 - 0.5/2.1) = 100 * (1 - 0.238) = 76.19
    assert pytest.approx(metrics['coherence_score'], 0.01) == 76.19
    # Omega = 76.19 * (1 - 0.5) = 38.095
    assert pytest.approx(metrics['omega_score'], 0.01) == 38.10


def test_fisher_coherence_bounds():
    """Ensure H is clipped between 0 and 1."""
    # Test negative H
    metrics_neg = calculate_omega_metrics(-0.5)
    assert metrics_neg['omega_score'] == 100.0

    # Test excessive H
    metrics_pos = calculate_omega_metrics(1.5)
    assert metrics_pos['omega_score'] == 0.0
