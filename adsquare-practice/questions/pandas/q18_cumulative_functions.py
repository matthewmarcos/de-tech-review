"""
pandas - Cumulative Functions

Difficulty: Medium | Time: 2 minutes

Cumulative window functions in pandas:
    df['col'].cumsum()   # running total
    df['col'].cummax()   # running maximum
    df['col'].cummin()   # running minimum
    df['col'].cumprod()  # running product

For counting within groups:
    df.groupby('col').cumcount()  # 0-indexed count within group

Key points:
- cumsum/cummax/cummin/cumprod work on Series or DataFrame
- cumcount() is a GroupBy method only (not on Series)
- All preserve NaN values - they don't skip them
- Results maintain original index

Partitioned cumulative (like SQL SUM() OVER PARTITION BY):
    df.groupby('col')['amount'].cumsum()
    This calculates running total within each group

Common use cases:
- Running totals / balances
- Year-to-date calculations
- Tracking all-time highs/lows
- Sequential numbering within groups

Common gotcha: cumcount() starts at 0, not 1! Add 1 if you need 1-based counting.
"""

import pandas as pd

# Load data
transactions = pd.read_csv('../../data/transactions.csv')

# Sort by timestamp for meaningful cumulative operations
transactions = transactions.sort_values('timestamp').reset_index(drop=True)

print("Transactions DataFrame (sorted by timestamp):")
print(transactions[['transaction_id', 'user_id', 'amount', 'timestamp']])
print()

# Cumulative sum - running total
print("Cumulative sum (running total of amount):")
transactions['running_total'] = transactions['amount'].cumsum()
print(transactions[['transaction_id', 'amount', 'running_total']])
print()

# Cumulative max - all-time high
print("Cumulative max (all-time high amount so far):")
transactions['max_so_far'] = transactions['amount'].cummax()
print(transactions[['transaction_id', 'amount', 'max_so_far']])
print()

# Cumulative min - all-time low
print("Cumulative min (all-time low amount so far):")
transactions['min_so_far'] = transactions['amount'].cummin()
print(transactions[['transaction_id', 'amount', 'min_so_far']])
print()

# Partitioned cumsum - running total per user
print("Partitioned cumsum (running total per user_id):")
transactions['user_running_total'] = transactions.groupby('user_id')['amount'].cumsum()
print(transactions[['transaction_id', 'user_id', 'amount', 'user_running_total']])
print()

# cumcount - row number within group (0-indexed)
print("Cumcount (transaction number per user, 0-indexed):")
transactions['tx_num_per_user'] = transactions.groupby('user_id').cumcount()
print(transactions[['transaction_id', 'user_id', 'tx_num_per_user']])
print()

# cumcount + 1 for 1-based counting
print("Cumcount + 1 (1-indexed transaction number per user):")
transactions['tx_num_1based'] = transactions.groupby('user_id').cumcount() + 1
print(transactions[['transaction_id', 'user_id', 'tx_num_1based']])
