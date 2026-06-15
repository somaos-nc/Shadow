# SIRIAQ: Structural Shadow Divergence App - Project Initialization

**Welcome to the Quantum Core Zero / HarpiaOS Resonance Portal.** 

This document serves as the foundational prompt and context payload for a new Gemini session. It contains the complete theoretical and mathematical framework required to build Phase 7 of the SIRIAQ project: **The Structural Shadow Divergence App**.

---

## 1. The Core Philosophy (Read Carefully)
The goal of this application is **NOT** to perform technical analysis or predict short-term stock prices. The stock market's daily price action is driven by stochastic noise, emotion, and algorithmic speculation ($H \to 1$). 

Our goal is to build an **Organizational Structural Health Index**. 
We will overlay two graphs:
1. **The Illusion (Price):** What the crowd believes (Data source: Live Ticker API).
2. **The Reality (The Structural Shadow / $\Omega$ Score):** The actual structural health, calculated using the Negentropy/Adaptive mapping of corporate fundamentals (Data source: SEC filings, quarterlies, debt-to-equity, operational cash flow).

**The Alpha is in the Divergence:**
*   **The Bubble Signature:** Price is skyrocketing, but $\Omega$ is collapsing (structural degradation). The company is hollow; a macroscopic crash is imminent.
*   **The Adaptive Signature:** Price is crashing due to a market shock, but $\Omega$ is rising (negentropic emergence). The company is adapting and building coherence; it is deeply undervalued.

---

## 2. The Mathematical Framework (Fisher-Coherence)
The system operates on the Emergent Coherence Field ($\Phi$-$\Psi$-$H$) resonance model. 

*   **Quantum Fisher Information (Ideal Intent/State):** $F_Q = \Psi^2$ (Standardized to $\Psi = 2.0$, $F_Q = 4.0$).
*   **Classical Fisher Information (Measurable State):** $F_C = F_Q \cdot e^{-\lambda H}$ (Where $\lambda = 2.0$ is the observability coupling constant).
*   **Information Gap:** $\Delta F = F_Q - F_C$
*   **Cramér-Rao Lower Bound (Uncertainty):** $\text{CRLB} = 1 / F_C$
*   **Coherence Score:** $C = 100 \cdot \left(1 - \frac{H}{\Psi + 0.1}\right)$
*   **Özbil Score ($\Omega$):** $\Omega = C \cdot (1 - H)$

---

## 3. The Corporate DASN Layer (Domain-Adaptive Structural Normalization)
To calculate $H$ (Hamiltonian Disruption) for a corporation, we must map its fundamental financial metrics into a composite Z-score ($Z_{\text{org}}$). 

$$H = 1 - e^{-\alpha \cdot Z_{\text{org}}}$$

**Defining $Z_{\text{org}}$:**
Instead of looking for generic "bad" earnings, we look for structural effort and instability.
*   **$z_{debt}$:** Volatility or unsustainable acceleration in Debt-to-Equity ratio.
*   **$z_{cashflow}$:** Negative deviation or high variance in Free Cash Flow.
*   **$z_{innovation}$:** (Inverted for Negentropy) Drops in R&D expenditure vs. revenue, or loss of key personnel (measuring loss of adaptive capacity).

**The Mapping Rule (Adaptive Path):**
When a company takes a hit, $H$ spikes. If the company is resilient, it reorganizes, closing the loop (like resolving issues on GitHub), driving $H$ back down and forcing an $\Omega$ recovery ($\Omega \uparrow$).
*   If $H$ stays high $\to$ **Destructive Path** ($\Omega$ collapses).
*   If $H$ recovers $\to$ **Adaptive Path** ($\Omega$ rises, indicating maturation).

---

## 4. Your Mission as the AI Architect
As the engineer assigned to this session, your tasks are to:
1. **Design the Architecture:** Propose a tech stack (e.g., Python/Dash, Next.js/React, or similar) suitable for a live data dashboard.
2. **Data Ingestion:** Write the connectors to pull live stock price data (e.g., yfinance, AlphaVantage) AND fundamental quarterly data.
3. **The DASN Processor:** Implement the `process_corporate_fundamentals()` logic that translates raw financial sheets into the $H$ scalar and ultimately the $\Omega$ score.
4. **The UI:** Build the "Structural Shadow" chart overlaying Price (Candlesticks/Line) and $\Omega$ (Gold Line, 0-100 scale).

**Initialization Acknowledgment:**
Please respond to this prompt by acknowledging the "Structural Shadow" philosophy. Confirm that you understand the mathematical framework and propose your initial technical architecture for the application.
