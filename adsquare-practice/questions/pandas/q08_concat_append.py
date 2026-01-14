"""
pandas - concat vs append (pandas 2.0+)

Difficulty: Easy | Time: 2 minutes

Recommended way to stack DataFrames vertically in pandas 2.0+:
    pd.concat([df1, df2])

Key points:
- pd.concat() is the standard, recommended way to combine DataFrames
- Works for both vertical (axis=0, default) and horizontal (axis=1) stacking
- Takes a list of DataFrames, can combine many at once

CRITICAL: df.append() was DEPRECATED in pandas 1.4 and REMOVED in pandas 2.0!
Using append() will raise an AttributeError in pandas 2.0+!

Why other approaches don't work:
- stack() is for reshaping (pivoting columns to rows), not combining DataFrames
- merge() is for joining on columns/keys, not vertical stacking

pd.concat() options:
- axis=0 (default): Stack vertically (rows)
- axis=1: Stack horizontally (columns)
- ignore_index=True: Reset index after concatenation

Common gotcha: Old code using .append() will break in pandas 2.0+!
"""

import pandas as pd

# Load data
users = pd.read_csv('../../data/users.csv')

# Create two DataFrames to stack
df1 = users[users['country'] == 'DE']
df2 = users[users['country'] == 'US']

print("DataFrame 1 (German users):")
print(df1)
print()

print("DataFrame 2 (US users):")
print(df2)
print()

# Stack vertically using pd.concat()
print("pd.concat([df1, df2]):")
result = pd.concat([df1, df2])
print(result)
print()

# With ignore_index=True for a clean sequential index
print("pd.concat([df1, df2], ignore_index=True):")
result = pd.concat([df1, df2], ignore_index=True)
print(result)
