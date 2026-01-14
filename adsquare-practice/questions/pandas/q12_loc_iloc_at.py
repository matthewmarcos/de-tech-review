"""
pandas - loc, iloc, at, iat

Difficulty: Medium | Time: 2 minutes

Quick reference:
- .loc[row_label, col_label]  - Label-based indexing
- .iloc[row_int, col_int]     - Integer position-based indexing
- .at[row_label, col_label]   - Fast scalar access by label
- .iat[row_int, col_int]      - Fast scalar access by integer position

When to use each:
- loc: When you have row/column labels (names)
- iloc: When you have integer positions (0, 1, 2...)
- at: Fast access to single value by label
- iat: Fast access to single value by position

Key points:
- Both loc and iloc can access rows AND columns
- They are NOT interchangeable - different indexing semantics
- at/iat are NOT deprecated; they're optimized for scalar access

Common gotcha: Using iloc with column names instead of column positions!
"""

import pandas as pd

# Load data
users = pd.read_csv('../../data/users.csv')

print("Users DataFrame:")
print(users)
print(f"\nIndex: {users.index.tolist()}")
print(f"Columns: {users.columns.tolist()}")
print()

# Using .loc (label-based)
print("Using .loc (label-based):")
print(f"  users.loc[0, 'country'] = '{users.loc[0, 'country']}'")
print()

# Using .iloc (integer position-based)
print("Using .iloc (integer position-based):")
print(f"  users.iloc[0, 1] = '{users.iloc[0, 1]}'")
print()

# Using .at (fast scalar by label)
print("Using .at (fast scalar by label):")
print(f"  users.at[0, 'country'] = '{users.at[0, 'country']}'")
print()

# Using .iat (fast scalar by position)
print("Using .iat (fast scalar by position):")
print(f"  users.iat[0, 1] = '{users.iat[0, 1]}'")
