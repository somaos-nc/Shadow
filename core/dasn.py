import numpy as np


def calculate_h_from_fundamentals(metrics: dict) -> float:
    """
    Translates corporate fundamentals into Hamiltonian Disruption (H).

    Args:
        metrics (dict): Financial metrics including:
            - debt_equity_variance
            - fcf_variance
            - rd_revenue_ratio_change

    Returns:
        float: Hamiltonian Disruption scalar (H), normalized 0-1.
    """
    required = [
        'debt_equity_variance',
        'fcf_variance',
        'rd_revenue_ratio_change'
    ]

    for req in required:
        if req not in metrics:
            raise ValueError(f"Missing required metric: {req}")

    # 1. Composite Z_org calculation
    # We aggregate instability vectors.
    # Higher debt/fcf variance increases instability.
    # Growth in innovation (positive change) decreases instability (negentropy).
    z_debt = metrics['debt_equity_variance']
    z_cashflow = metrics['fcf_variance']
    
    # We invert innovation change: +0.02 (growth) becomes -0.02
    z_innovation = -metrics['rd_revenue_ratio_change']

    z_org = z_debt + z_cashflow + z_innovation

    # 2. Mapping to H scalar via DASN Layer formula
    # H = 1 - e^(-alpha * Z_org)
    # alpha = 0.1 serves as the normalization coupling constant
    alpha = 0.1

    # We clip Z_org to 0 to ensure H doesn't go negative
    # (though H will naturally be 0 if Z_org is 0)
    h = 1.0 - np.exp(-alpha * max(0, z_org))

    return float(h)
