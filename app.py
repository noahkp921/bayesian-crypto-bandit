import streamlit as st
import numpy as np
import pandas as pd
import ccxt
from scipy.stats import beta
import plotly.graph_objects as go

# 1. Page Config
st.set_page_config(page_title="Bayesian Crypto Bandit", layout="wide")
st.title("📈 Bayesian Strategy Optimizer")
st.write("This AI agent uses **Thompson Sampling** to find the best crypto strategy in real-time.")

# 2. Initialize the Bandit in Session State (so it doesn't reset on refresh)
if 'alphas' not in st.session_state:
    st.session_state.strategies = ["Trend Follower", "Mean Reversion", "Breakout"]
    st.session_state.alphas = np.ones(len(st.session_state.strategies))
    st.session_state.betas = np.ones(len(st.session_state.strategies))
    st.session_state.history = []

# 3. Sidebar Controls
st.sidebar.header("Settings")
pair = st.sidebar.selectbox("Trading Pair", ["BTC/USDT", "ETH/USDT", "SOL/USDT"])
run_agent = st.sidebar.toggle("Run Live Agent")

# 4. Visualization Logic
def plot_distributions():
    x = np.linspace(0, 1, 100)
    fig = go.Figure()
    
    for i, name in enumerate(st.session_state.strategies):
        y = beta.pdf(x, st.session_state.alphas[i], st.session_state.betas[i])
        fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name=name, fill='tozeroy'))
    
    fig.update_layout(title="Belief Distributions (Confidence)", 
                      xaxis_title="Predicted Win Rate", 
                      yaxis_title="Density")
    return fig

# 5. Main UI Layout
col1, col2 = st.columns([2, 1])

with col1:
    chart_placeholder = st.empty()
    chart_placeholder.plotly_chart(plot_distributions(), use_container_width=True)

with col2:
    st.subheader("Agent Stats")
    stats_df = pd.DataFrame({
        "Strategy": st.session_state.strategies,
        "Successes": st.session_state.alphas - 1,
        "Failures": st.session_state.betas - 1
    })
    st.table(stats_df)

# 6. Live Update Simulation
if run_agent:
    # In a real app, you'd fetch live CCXT data here
    # For now, we simulate a 'tick' for demonstration
    idx = np.random.randint(0, 3) # The agent "chooses"
    success = np.random.random() < 0.55 # Simulate a 55% win rate
    
    st.session_state.alphas[idx] += 1 if success else 0
    st.session_state.betas[idx] += 0 if success else 1
    
    st.rerun() # Refresh the UI to show the new curve