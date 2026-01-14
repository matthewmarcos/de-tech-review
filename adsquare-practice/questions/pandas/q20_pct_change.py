"""
pandas - Percent Change

Difficulty: Medium | Time: 2 minutes

Calculate percentage change between rows:
    df['col'].pct_change()             # change from previous row
    df['col'].pct_change(periods=2)    # change from 2 rows ago

Key points:
- Returns decimal (0.5 = 50% increase, -0.25 = 25% decrease)
- First row(s) will be NaN (no previous value to compare)
- Handles division by zero gracefully (returns inf or NaN)
- periods parameter controls how many rows back to compare

Partitioned percent change (per group):
    df.groupby('col')['value'].pct_change()
    Calculates change within each group independently

Formula: (current - previous) / previous
- 100 -> 150 gives 0.5 (50% increase)
- 100 -> 75 gives -0.25 (25% decrease)
- 100 -> 100 gives 0.0 (no change)

Common use cases:
- Growth rates (revenue, users, etc.)
- Stock price returns
- Period-over-period comparisons

Common gotcha: Result is a decimal, not a percentage!
Multiply by 100 if you need percentage format.
"""

import pandas as pd

# Load data
transactions = pd.read_csv('../../data/transactions.csv')

# Sort by timestamp for meaningful comparisons
transactions = transactions.sort_values('timestamp').reset_index(drop=True)

print("Transactions DataFrame (sorted by timestamp):")
print(transactions[['transaction_id', 'user_id', 'amount', 'timestamp']])
print()

# Simple percent change from previous row
print("Percent change from previous transaction:")
transactions['pct_change'] = transactions['amount'].pct_change()
print(transactions[['transaction_id', 'amount', 'pct_change']])
print()

# Percent change as actual percentage (multiply by 100)
print("Percent change as percentage (x100):")
transactions['pct_change_fmt'] = transactions['amount'].pct_change() * 100
print(transactions[['transaction_id', 'amount', 'pct_change_fmt']])
print()

# Percent change over 2 periods
print("Percent change over 2 periods (compare to 2 rows ago):")
transactions['pct_change_2'] = transactions['amount'].pct_change(periods=2)
print(transactions[['transaction_id', 'amount', 'pct_change_2']])
print()

# Partitioned percent change - within each user
print("Partitioned percent change (per user_id):")
transactions['pct_change_per_user'] = transactions.groupby('user_id')['amount'].pct_change()
print(transactions[['transaction_id', 'user_id', 'amount', 'pct_change_per_user']])
print()

# Combine with shift to show comparison explicitly
print("Showing previous value alongside percent change:")
transactions['prev_amount'] = transactions['amount'].shift(1)
transactions['change_pct'] = transactions['amount'].pct_change()
print(transactions[['transaction_id', 'prev_amount', 'amount', 'change_pct']])
