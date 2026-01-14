"""
pandas - query() vs Boolean Indexing

Difficulty: Easy | Time: 2 minutes

Key difference:
- df.query('country == "DE" and age > 30')  # String expression
- df[(df['country'] == 'DE') & (df['age'] > 30)]  # Boolean Series

Advantages of query():
- Cleaner syntax for complex conditions
- Can use 'and/or' instead of '&/|'
- Can reference local variables with @variable
- Often faster for larger DataFrames (uses numexpr)

Advantages of boolean indexing (df[]):
- More explicit and Pythonic
- Easier to build conditions programmatically
- Works with any boolean Series

Key points:
- query() isn't always faster; depends on data size and numexpr
- query() can filter on multiple columns: query('a > 5 and b < 10')
- Boolean indexing is NOT deprecated

Common gotcha: Mixing up the syntax between the two methods!
"""

import pandas as pd

# Load data
users = pd.read_csv('../../data/users.csv')

print("Users DataFrame:")
print(users)
print()

# Using query() - string expression syntax
print("Using query():")
print(users.query('country == "DE" and age > 30'))
print()

# Using boolean indexing - boolean Series syntax
print("Using boolean indexing:")
print(users[(users['country'] == 'DE') & (users['age'] > 30)])
