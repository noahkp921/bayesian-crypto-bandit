# Bayesian Crypto Strategy Bandit
> An adaptive Reinforcement Learning agent using Thompson Sampling to optimize trading strategies in real-time.

---

## Project Overview
In volatile markets, no single trading strategy works all the time. This project implements a **Multi-Armed Bandit (MAB)** framework to evaluate three distinct trading hypotheses:
* **Trend Following** (Momentum-based)
* **Mean Reversion** (Mean-reverting oscillators)
* **Breakout** (Volatility expansion)

---

## The Statistics & AI Core

### 1. Bayesian Inference
The agent treats the "win rate" of each strategy as a random variable. We use the **Beta-Bernoulli Conjugacy** to update our beliefs:
* **Prior:** $Beta(1, 1)$ (Zero initial knowledge)
* **Likelihood:** Bernoulli (Success/Failure of a predicted trade)
* **Posterior:** $Beta(\alpha + successes, \beta + failures)$

### 2. Thompson Sampling
To solve the **Exploration vs. Exploitation** tradeoff, the agent samples from each strategy's posterior distribution and selects the one with the highest expected value.

---

## Live Dashboard
![Project Demo](dashboard_demo.jpg)
*Figure 1: Real-time visualization of probability density functions (PDFs) for each strategy.*

---

## Tech Stack
| Category | Tools |
| :--- | :--- |
| **Language** | Python 3.x |
| **Market Data** | CCXT (Binance API) |
| **Statistics** | SciPy, NumPy |
| **Frontend** | Streamlit, Plotly |

---

## Getting Started

### 1. Setup Environment
```bash
python -m venv env
source env/bin/activate  # Mac/Linux
.\env\Scripts\activate   # Windows
pip install -r requirements.txt