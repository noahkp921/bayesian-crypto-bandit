import ccxt
import numpy as np
import time
from datetime import datetime

# 1. Setup Exchange (Public connection)
exchange = ccxt.binance()

class BayesianCryptoBandit:
    def __init__(self, strategy_names):
        self.names = strategy_names
        self.alphas = np.ones(len(strategy_names)) # Prior: Successes
        self.betas = np.ones(len(strategy_names))  # Prior: Failures

    def get_best_strategy(self):
        # Thompson Sampling
        samples = [np.random.beta(self.alphas[i], self.betas[i]) for i in range(len(self.names))]
        return np.argmax(samples)

    def update_beliefs(self, idx, success):
        if success:
            self.alphas[idx] += 1
        else:
            self.betas[idx] += 1

# 2. Simple Strategy Logic (Example: Price Change)
def check_strategy_success(ohlcv, strategy_type):
    """
    Simulates if a strategy was 'correct' over the last period.
    success = 1 if the prediction came true.
    """
    close_prices = [x[4] for x in ohlcv]
    current_price = close_prices[-1]
    prev_price = close_prices[-2]
    
    if strategy_type == "Trend Follower":
        # Success if it was green and we stayed green
        return 1 if current_price > prev_price else 0
    elif strategy_type == "Mean Reversion":
        # Success if it was a big drop followed by a bounce
        return 1 if (prev_price < close_prices[-3] and current_price > prev_price) else 0
    return 0

# 3. Live Execution Loop
bandit = BayesianCryptoBandit(["Trend Follower", "Mean Reversion", "Random Walk"])

print(f"--- Starting Bayesian Live Tracker for BTC/USDT ---")

while True:
    try:
        # Fetch last 10 minutes of 1-minute candles
        ohlcv = exchange.fetch_ohlcv('BTC/USDT', timeframe='1m', limit=10)
        
        # Thompson Sampling: Which strategy does the AI 'trust' right now?
        chosen_idx = bandit.get_best_strategy()
        
        # Evaluate: Would the chosen strategy have worked in the last minute?
        success = check_strategy_success(ohlcv, bandit.names[chosen_idx])
        bandit.update_beliefs(chosen_idx, success)
        
        # Display Results
        current_time = datetime.now().strftime("%H:%M:%S")
        print(f"[{current_time}] Chosen: {bandit.names[chosen_idx]} | Success: {bool(success)}")
        for i, name in enumerate(bandit.names):
            win_rate = bandit.alphas[i] / (bandit.alphas[i] + bandit.betas[i])
            print(f"  > {name}: {win_rate:.2%} confidence")
            
        time.sleep(60) # Wait for the next candle
        
    except Exception as e:
        print(f"Error: {e}")
        time.sleep(10)