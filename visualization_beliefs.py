import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import beta

def plot_bandit_beliefs(bandit):
    x = np.linspace(0, 1, 500)
    plt.figure(figsize=(10, 6))
    
    for i in range(len(bandit.names)):
        # Calculate the PDF of the Beta distribution for each strategy
        y = beta.pdf(x, bandit.alphas[i], bandit.betas[i])
        
        # Plot the curve
        line, = plt.plot(x, y, label=f"{bandit.names[i]} (α={int(bandit.alphas[i])}, β={int(bandit.betas[i])})")
        plt.fill_between(x, 0, y, alpha=0.2)
        
        # Mark the MAP (Maximum A Posteriori) - the most likely win rate
        map_estimate = (bandit.alphas[i] - 1) / (bandit.alphas[i] + bandit.betas[i] - 2) if (bandit.alphas[i] + bandit.betas[i] > 2) else 0.5
        plt.axvline(map_estimate, color=line.get_color(), linestyle='--', alpha=0.5)

    plt.title("Bayesian Strategy Confidence (Beta Distributions)", fontsize=14)
    plt.xlabel("Probability of Profitable Trade (Win Rate)", fontsize=12)
    plt.ylabel("Density (Confidence)", fontsize=12)
    plt.legend()
    plt.grid(axis='y', alpha=0.3)
    plt.show()