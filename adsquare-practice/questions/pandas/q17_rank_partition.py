"""
pandas - Rank with Partition

Difficulty: Medium | Time: 2 minutes

Pandas equivalent of SQL RANK() OVER (PARTITION BY col ORDER BY col2):
    df.groupby('partition_col')['value_col'].rank(method='min')

Rank methods (like different SQL window functions):
- method='min' - RANK(): ties get same rank, gaps after (1,1,3,4)
- method='dense' - DENSE_RANK(): ties get same rank, no gaps (1,1,2,3)
- method='first' - ROW_NUMBER(): unique ranks by position (1,2,3,4)
- method='average' - ties get average rank (1.5,1.5,3,4) - default
- method='max' - ties get max rank (2,2,3,4)

Key points:
- Use groupby() for PARTITION BY behavior
- Default is ascending=True (lowest value = rank 1)
- Use ascending=False for descending order (highest value = rank 1)
- Ranks are float by default due to potential averages

Common use cases:
- Top N per group
- Percentile rankings
- Identifying duplicates with same rank

Common gotcha: Forgetting that default method is 'average', not 'min' (SQL's RANK)!
"""

import pandas as pd

# Load data
transactions = pd.read_csv('../../data/transactions.csv')

print("Transactions DataFrame:")
print(transactions[['transaction_id', 'user_id', 'amount', 'status']])
print()

# Simple rank by amount (no partition)
print("Rank by amount (method='min', like SQL RANK()):")
transactions['rank_by_amount'] = transactions['amount'].rank(method='min')
print(transactions[['transaction_id', 'amount', 'rank_by_amount']].sort_values('amount'))
print()

# Dense rank by amount
print("Dense rank by amount (method='dense', like SQL DENSE_RANK()):")
transactions['dense_rank'] = transactions['amount'].rank(method='dense')
print(transactions[['transaction_id', 'amount', 'dense_rank']].sort_values('amount'))
print()

# Row number equivalent
print("Row number (method='first', like SQL ROW_NUMBER()):")
transactions['row_num'] = transactions['amount'].rank(method='first')
print(transactions[['transaction_id', 'amount', 'row_num']].sort_values('amount'))
print()

# Partitioned rank - rank within each status group
print("Rank by amount WITHIN each status (PARTITION BY status ORDER BY amount):")
transactions['rank_per_status'] = transactions.groupby('status')['amount'].rank(method='min')
print(transactions[['transaction_id', 'status', 'amount', 'rank_per_status']].sort_values(['status', 'amount']))
print()

# Descending rank (highest = rank 1)
print("Descending rank (highest amount = rank 1):")
transactions['rank_desc'] = transactions['amount'].rank(method='min', ascending=False)
print(transactions[['transaction_id', 'amount', 'rank_desc']].sort_values('rank_desc'))
