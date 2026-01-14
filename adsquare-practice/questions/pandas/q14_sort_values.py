"""
pandas - Sorting by Multiple Columns

Difficulty: Easy | Time: 2 minutes

Correct syntax for sorting by multiple columns with different directions:
    users.sort_values(['country', 'age'], ascending=[True, False])

Key points:
- sort_values() accepts a list of columns
- ascending parameter accepts a list matching the columns
- [True, False] means: country ascending, age descending

Why other approaches fail:
- ascending=False: Applies to ALL columns, not just one
- Chaining sort_values(): Overwrites the first sort (only last sort remains)
- .sort() with 'order' parameter: No such method exists

Key notes:
- ascending can be bool (applies to all) or list (one per column)
- Default is ascending=True for all columns

Common gotcha: Using a single boolean for ascending when sorting multiple
columns with different directions!
"""

import pandas as pd

# Load data
users = pd.read_csv('../../data/users.csv')

print("Original data:")
print(users[['country', 'age']])
print()

# Sort by country (ascending) and age (descending)
result = users.sort_values(['country', 'age'], ascending=[True, False])

print("Sorted by country (asc) and age (desc):")
print(result[['country', 'age']])
