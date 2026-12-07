"""
Example analysis: Synthetic structural time series.

Simulates an abstract protein distance over time under two conditions and computes statistics.
"""
import numpy as np
import pandas as pd

# Synthetic time-series for two conditions
time = np.arange(0, 100)
# Condition A: noise around a sine wave
obsA = np.sin(time * 0.1) + 0.1 * np.random.randn(len(time))
# Condition B: noise around a cosine wave
obsB = np.cos(time * 0.1) + 0.1 * np.random.randn(len(time))

# Save to CSV (for illustration)
df = pd.DataFrame({'time': time, 'condA': obsA, 'condB': obsB})
df.to_csv("data/synthetic_time_series.csv", index=False)

# Simple analysis
meanA = np.mean(obsA)
meanB = np.mean(obsB)
print(f"Mean distance (Condition A): {meanA:.3f}")
print(f"Mean distance (Condition B): {meanB:.3f}")
# Compute correlation between the two series (illustrating comparison)
corr = np.corrcoef(obsA, obsB)[0,1]
print(f"Correlation between A and B: {corr:.2f}")
