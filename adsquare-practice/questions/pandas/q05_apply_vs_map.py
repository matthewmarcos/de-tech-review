"""
pandas - apply() vs map()

Difficulty: Medium | Time: 2 minutes

Key difference:
- map() is element-wise only, accepts dict, Series, or function
- apply() can access the entire Series/DataFrame, more flexible but slower

When to use map():
- Replacing values with a dictionary: series.map({'old': 'new'})
- Simple element-wise transformations: series.map(lambda x: x.upper())
- When you have a lookup dictionary or Series

When to use apply():
- When you need access to the entire object
- For DataFrame row/column operations
- For complex transformations

Performance note:
- map() is generally faster for simple operations
- For element-wise operations, prefer map() over apply()

Common misconceptions:
- apply() works on both Series and DataFrames (not just DataFrames)
- They are NOT completely interchangeable - apply() can do more, map() is simpler/faster
- map() is NOT deprecated
"""

import pandas as pd

# Load data
users = pd.read_csv('../../data/users.csv')

print("Users DataFrame:")
print(users[['user_id', 'country', 'platform']])
print()

# Using map() with a dictionary for value replacement
country_names = {
  'DE': 'Germany',
  'US': 'United States',
  'FR': 'France',
  'UK': 'United Kingdom',
  'ES': 'Spain'
}
print("Using map() with a dictionary:")
print(users['country'].map(country_names))
print()

# Using apply() with a function
print("Using apply() with a function:")
print(users['country'].apply(lambda x: f"Country: {x}"))
