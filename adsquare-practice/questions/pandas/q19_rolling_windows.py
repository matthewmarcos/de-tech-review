"""
pandas - Rolling Windows

Difficulty: Medium | Time: 2 minutes

Rolling window calculations in pandas:
    df['col'].rolling(window=3).mean()  # 3-period moving average
    df['col'].rolling(window=3).sum()   # 3-period rolling sum
    df['col'].rolling(window=3).std()   # 3-period rolling std deviation

Key parameters:
- window: size of the moving window (required)
- min_periods: minimum observations needed (default = window size)
- center: whether to center the window (default = False, looks backward)

Key points:
- By default, first (window-1) rows are NaN (not enough data)
- Set min_periods=1 to calculate with fewer observations at start
- center=True centers the window around each point (useful for smoothing)
- Works with any aggregation: mean, sum, std, min, max, count, etc.

Partitioned rolling (per group):
    df.groupby('col')['value'].rolling(3).mean()
    Note: Returns MultiIndex, may need .reset_index() or .droplevel()

Common use cases:
- Moving averages for smoothing time series
- Rolling volatility (std) for financial data
- Trend detection

Common gotcha: Forgetting that rolling() returns a Rolling object -
you must chain an aggregation like .mean() or .sum()!
"""

import pandas as pd

# Load data
transactions = pd.read_csv('../../data/transactions.csv')

# Sort by timestamp for meaningful rolling calculations
transactions = transactions.sort_values('timestamp').reset_index(drop=True)

print("Transactions DataFrame (sorted by timestamp):")
print(transactions[['transaction_id', 'amount', 'timestamp']])
print()

# Simple rolling mean (3-period moving average)
print("3-period rolling mean (moving average):")
transactions['rolling_mean_3'] = transactions['amount'].rolling(window=3).mean()
print(transactions[['transaction_id', 'amount', 'rolling_mean_3']])
print()

# Rolling sum
print("3-period rolling sum:")
transactions['rolling_sum_3'] = transactions['amount'].rolling(window=3).sum()
print(transactions[['transaction_id', 'amount', 'rolling_sum_3']])
print()

# Rolling with min_periods=1 (calculate even with fewer observations)
print("3-period rolling mean with min_periods=1 (no NaN at start):")
transactions['rolling_mean_minp1'] = transactions['amount'].rolling(window=3, min_periods=1).mean()
print(transactions[['transaction_id', 'amount', 'rolling_mean_minp1']])
print()

# Centered rolling window
print("3-period centered rolling mean (for smoothing):")
transactions['rolling_centered'] = transactions['amount'].rolling(window=3, center=True).mean()
print(transactions[['transaction_id', 'amount', 'rolling_centered']])
print()

# Rolling standard deviation (volatility)
print("3-period rolling standard deviation:")
transactions['rolling_std'] = transactions['amount'].rolling(window=3).std()
print(transactions[['transaction_id', 'amount', 'rolling_std']])
print()

# Rolling min and max
print("3-period rolling min and max:")
transactions['rolling_min'] = transactions['amount'].rolling(window=3).min()
transactions['rolling_max'] = transactions['amount'].rolling(window=3).max()
print(transactions[['transaction_id', 'amount', 'rolling_min', 'rolling_max']])
