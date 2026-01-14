"""
pandas - Shift (LAG/LEAD equivalent)

Difficulty: Medium | Time: 2 minutes

Pandas equivalent of SQL LAG and LEAD window functions:
    df['col'].shift(1)   # LAG - get previous row's value
    df['col'].shift(-1)  # LEAD - get next row's value

Key points:
- shift(1) moves values DOWN by 1 (previous value, like SQL LAG)
- shift(-1) moves values UP by 1 (next value, like SQL LEAD)
- First/last rows get NaN where there's no previous/next value
- Default fill_value is NaN, but can be customized

Partitioned (like SQL LAG() OVER PARTITION BY):
    df.groupby('user_id')['amount'].shift(1)
    This shifts within each group, not across the entire DataFrame

Common use cases:
- Calculate difference from previous value: df['diff'] = df['amount'] - df['amount'].shift(1)
- Compare to previous period
- Time series analysis

Common gotcha: Forgetting that shift() doesn't respect grouping by default!
Use groupby().shift() for partitioned window operations.
"""

import pandas as pd

# Load data
transactions = pd.read_csv('../../data/transactions.csv')

# Sort by user and timestamp for meaningful window operations
transactions = transactions.sort_values(['user_id', 'timestamp']).reset_index(drop=True)

print("Transactions DataFrame (sorted by user_id, timestamp):")
print(transactions[['transaction_id', 'user_id', 'amount', 'timestamp']])
print()

# Simple shift (LAG) - previous row's amount
print("LAG: Previous row's amount (shift(1)):")
transactions['prev_amount'] = transactions['amount'].shift(1)
print(transactions[['transaction_id', 'user_id', 'amount', 'prev_amount']])
print()

# LEAD - next row's amount
print("LEAD: Next row's amount (shift(-1)):")
transactions['next_amount'] = transactions['amount'].shift(-1)
print(transactions[['transaction_id', 'user_id', 'amount', 'next_amount']])
print()

# Partitioned shift - LAG within each user_id group
print("Partitioned LAG: Previous amount per user (groupby + shift):")
transactions['prev_amount_per_user'] = transactions.groupby('user_id')['amount'].shift(1)
print(transactions[['transaction_id', 'user_id', 'amount', 'prev_amount_per_user']])
print()

# Calculate difference from previous transaction
print("Difference from previous amount:")
transactions['amount_diff'] = transactions['amount'] - transactions['amount'].shift(1)
print(transactions[['transaction_id', 'amount', 'amount_diff']])
