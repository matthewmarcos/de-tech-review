"""
pandas - reset_index()

Difficulty: Easy | Time: 2 minutes

What reset_index() does by default:
1. Moves the current index to become a regular column
2. Creates a new default integer index (0, 1, 2, ...)
3. Returns a NEW DataFrame (doesn't modify in place)

The drop parameter:
- drop=False (default): Old index becomes a column
- drop=True: Old index is discarded entirely

Key points:
- Works fine even if index has no name (column will be named 'index')
- Returns a new DataFrame, doesn't modify in place (unless inplace=True)

Common gotcha: Not knowing that reset_index() preserves the old index as a column!
If you want to discard the old index, use drop=True.
"""

import pandas as pd

# Load data
users = pd.read_csv('../../data/users.csv')

# Create a DataFrame with custom index
indexed_df = users.set_index('country')
print("DataFrame with 'country' as index:")
print(indexed_df.head(3))
print()

# reset_index() without drop=True
print("After reset_index() - old index becomes a column:")
print(indexed_df.reset_index().head(3))
print()

# reset_index() with drop=True
print("After reset_index(drop=True) - old index is discarded:")
print(indexed_df.reset_index(drop=True).head(3))
