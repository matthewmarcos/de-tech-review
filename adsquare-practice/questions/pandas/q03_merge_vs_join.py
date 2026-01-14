"""
pandas - Merge vs Join

Difficulty: Medium | Time: 2 minutes

Key difference between df1.merge(df2) and df1.join(df2):
- merge() joins on COLUMNS by default (looks for common column names)
- join() joins on INDEX by default (expects df2's index to be the join key)

When to use which:
- Use merge() when joining on column values (most common case)
- Use join() when df2 has the join key as its index

These are equivalent:
    users.merge(transactions, on='user_id')
    users.join(transactions.set_index('user_id'), on='user_id')

Common misconceptions:
- Both support all join types (inner, outer, left, right) via 'how' parameter
- Performance isn't the key distinction; they have different default behaviors
- Neither modifies DataFrames in place by default; both return new DataFrames

Common gotcha: Using join() when you need merge() - join() expects the right
DataFrame's index to be the join key!
"""

import pandas as pd

# Load data
users = pd.read_csv('../../data/users.csv')
transactions = pd.read_csv('../../data/transactions.csv')

print("users DataFrame:")
print(users.head(3))
print()

print("transactions DataFrame:")
print(transactions.head(3))
print()

# Using merge() on 'user_id' column
print("Merged on 'user_id' column:")
result = users.merge(transactions[['user_id', 'amount']], on='user_id')
print(result.head())
