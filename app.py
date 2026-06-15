import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from data.ingestion import get_ticker_data
from core.dasn import calculate_h_from_fundamentals
from core.fisher_coherence import calculate_omega_metrics

# Page Config
st.set_page_config(
    page_title="Structural Shadow Divergence",
    layout="wide"
)

st.title("SIRIAQ: Structural Shadow Divergence App")
st.markdown(r"""
**The Illusion vs. The Reality**
Overlaying Market Price with the Organizational Structural
Health Index ($\Omega$).
""")

# Sidebar
st.sidebar.header("Configuration")
ticker_symbol = st.sidebar.text_input("Enter Ticker Symbol", value="AAPL")

if st.sidebar.button("Analyze"):
    with st.spinner(f"Resonating with {ticker_symbol} coherence field..."):
        try:
            # Force reload of modules to ensure the process uses latest logic
            import importlib
            import core.dasn
            import core.fisher_coherence
            import data.ingestion
            importlib.reload(core.dasn)
            importlib.reload(core.fisher_coherence)
            importlib.reload(data.ingestion)
            
            # 1. Ingestion - No cache to ensure fresh resonance
            def fetch_data(symbol):
                return data.ingestion.get_ticker_data(symbol)

            data = fetch_data(ticker_symbol)
            prices = data['prices']
            fundamentals = data['fundamentals']

            # 2. Processing
            h = calculate_h_from_fundamentals(fundamentals)
            omega_metrics = calculate_omega_metrics(h)
            omega_score = omega_metrics['omega_score']

            # 3. Metrics Display
            col1, col2, col3 = st.columns(3)
            with col1:
                current_price = prices['Close'].iloc[-1]
                st.metric("Current Price", f"${current_price:.2f}")
            with col2:
                st.metric(
                    r"Structural Shadow ($\Omega$)",
                    f"{omega_score:.1f}/100"
                )
            with col3:
                st.metric(
                    r"Hamiltonian Disruption ($H$)",
                    f"{h:.3f}",
                    delta=f"{h:.3f}",
                    delta_color="inverse"
                )

            # 4. Visualization
            # Create figure with secondary y-axis
            fig = make_subplots(specs=[[{"secondary_y": True}]])

            # Price Line
            fig.add_trace(
                go.Scatter(
                    x=prices.index, y=prices['Close'],
                    name="Price (The Illusion)",
                    line=dict(color='cyan', width=2)
                ),
                secondary_y=False,
            )

            # Omega Line (Current value as a baseline)
            fig.add_trace(
                go.Scatter(
                    x=prices.index, y=[omega_score] * len(prices),
                    name="Shadow Ω (The Reality)",
                    line=dict(color='gold', width=3, dash='dash')
                ),
                secondary_y=True,
            )

            # Configure axes
            fig.update_layout(
                title_text=f"{ticker_symbol} Structural Shadow Analysis",
                template="plotly_dark",
                hovermode="x unified",
                legend=dict(orientation="h", yanchor="bottom", y=1.02)
            )

            fig.update_yaxes(title_text="Price ($)", secondary_y=False)
            fig.update_yaxes(
                title_text="Ω Score", secondary_y=True, range=[0, 100]
            )

            st.plotly_chart(fig, use_container_width=True)

            # 5. Interpretation
            st.subheader("Divergence Signature")
            if h < 0.3 and current_price < (prices.mean()['Close']):
                st.success(
                    "**Adaptive Signature Detected:** "
                    "Price is depressed but Ω is high. Strong negentropic "
                    "emergence; potential deep value."
                )
            elif h > 0.6 and current_price > (prices.mean()['Close'] * 1.2):
                st.error(
                    "**Bubble Signature Detected:** "
                    "Price is skyrocketing while Ω indicates high "
                    "Hamiltonian disruption. High structural instability."
                )
            else:
                st.info("No extreme divergence signatures detected.")

        except Exception as e:
            st.error(f"Error during resonance: {e}")
else:
    st.info("Enter a ticker and click 'Analyze' to begin.")
