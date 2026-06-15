import numpy as np


def calculate_omega_metrics(h: float) -> dict:
    """
    Calculates the Fisher-Coherence metrics based on Hamiltonian Disruption.

    Args:
        h (float): Hamiltonian Disruption score (H), normalized 0-1.

    Returns:
        dict: A dictionary containing F_Q, F_C, coherence_score,
              and omega_score.
    """
    # 1. Constants from SIRIAQ framework
    psi = 2.0  # Standardized Ideal Intent
    f_q = 4.0  # Quantum Fisher Information (psi^2)
    lam = 2.0  # Observability coupling constant (lambda)

    # 2. Input clipping (Ensuring H is within 0-1)
    h_clipped = np.clip(h, 0.0, 1.0)

    # 3. Classical Fisher Information (Measurable State)
    # F_C = F_Q * e^(-lambda * H)
    f_c = f_q * np.exp(-lam * h_clipped)

    # 4. Coherence Score (C)
    # C = 100 * (1 - H / (psi + 0.1))
    coherence_score = 100.0 * (1.0 - (h_clipped / (psi + 0.1)))

    # 5. Özbil Score (Omega)
    # Omega = C * (1 - H)
    omega_score = coherence_score * (1.0 - h_clipped)

    return {
        "F_Q": f_q,
        "F_C": f_c,
        "coherence_score": coherence_score,
        "omega_score": omega_score
    }
