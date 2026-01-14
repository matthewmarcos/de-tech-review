"""
pandas - Boolean Filtering

Difficulty: Easy | Time: 2 minutes

Correct syntax for filtering with multiple conditions:
    users[(users['country'] == 'DE') & (users['age'] > 30)]

Key points:
- Use `&` (bitwise AND) operator, NOT `and` (logical AND)
- Each condition MUST be wrapped in parentheses (required for operator precedence)
- This is the standard pandas boolean indexing syntax

Why NOT use `and`:
- `and` raises ValueError because pandas can't determine truth value of a Series
- `and` works on scalars, not arrays
- `&` works element-wise on arrays/Series

Other incorrect approaches:
- .filter() is for filtering columns by name or regex, not for row filtering
- .where() replaces values that DON'T match with NaN, it doesn't filter rows

Common gotcha: Using 'and' instead of '&' is one of the most common pandas mistakes!

---

Python	Pandas	Example
and	&	(df['a'] > 1) & (df['b'] < 5)
or	\|	(df['a'] > 1) \| (df['b'] < 5)
not	~	~(df['a'] > 1)
in	.isin()	df['a'].isin([1, 2, 3])
not in	~.isin()	~df['a'].isin([1, 2, 3])


"""

import pandas as pd

# Load data
users = pd.read_csv('../../data/users.csv')

print("Users DataFrame:")
print(users)
print()

# Boolean filtering with multiple conditions
print("Filtering: country == 'DE' AND age > 30")
# result = users[(users['country'] == 'DE') | (users['age'] > 30)]
result = users.copy()
result['is_older_than_30'] = result['age'] > 30
# result = users[users['country'].isin(['DE', 'US'])]
# result = users['country'].isin(['DE', 'US'])
print(result)
