"""
pandas - GroupBy with Multiple Aggregations

Difficulty: Medium | Time: 2 minutes

Correct syntax for calculating multiple aggregations (sum AND mean) on a column:
    transactions.groupby('status')['amount'].agg(['sum', 'mean'])

Key points:
- .agg() accepts a list of function names as strings
- Returns a DataFrame with 'sum' and 'mean' as columns
- Each group gets both aggregations calculated

Alternative correct syntaxes:
- .agg({'amount': ['sum', 'mean']})  # dict syntax
- .agg(total=('amount', 'sum'), average=('amount', 'mean'))  # named aggregation

Why these are WRONG:
- .sum().mean() chains operations: first sums by group, then takes mean of sums (single number)
- .agg(sum='amount', mean='amount') is incorrect syntax for named aggregation
- .aggregate(sum, mean) needs strings in a list, not bare function names
"""

import pandas as pd

# Load data
transactions = pd.read_csv('../../data/transactions.csv')

print("Transactions DataFrame:")
print(transactions[['status', 'amount']])
print()

# GroupBy with multiple aggregations
print("GroupBy 'status' with sum and mean of 'amount':")
# result = transactions.groupby('status')['amount'].agg(['sum', 'mean'])
result = transactions.groupby('status')['amount'].transform(lambda x: x.sum())
print(result)
print()

# =============================================================================
# 10 MORE GROUPBY EXAMPLES
# =============================================================================

# 1. transform() - Calculate group mean and broadcast back to original shape
print("1. transform() - Group mean broadcast to original rows:")
transactions['group_mean'] = transactions.groupby('status')['amount'].transform('mean')
print(transactions[['status', 'amount', 'group_mean']])
print()

# 2. transform() - Normalize values within each group (z-score)
print("2. transform() - Normalize within groups (z-score):")
transactions['normalized'] = transactions.groupby('status')['amount'].transform(
  lambda x: (x - x.mean()) / x.std() if x.std() > 0 else 0
)
print(transactions[['status', 'amount', 'normalized']])
print()

# 3. transform() - Rank within each group
print("3. transform() - Rank within groups:")
transactions['rank_in_group'] = transactions.groupby('status')['amount'].transform('rank')
print(transactions[['status', 'amount', 'rank_in_group']])
print()

# 4. transform() - Percentage of group total
print("4. transform() - Percentage of group total:")
transactions['pct_of_group'] = transactions.groupby('status')['amount'].transform(
  lambda x: x / x.sum() * 100
)
print(transactions[['status', 'amount', 'pct_of_group']])
print()

# 5. filter() - Keep only groups meeting a condition
print("5. filter() - Keep groups with total amount > 200:")
filtered = transactions.groupby('status').filter(lambda x: x['amount'].sum() > 200)
print(filtered)
print()

# 6. apply() - Custom function on each group
print("6. apply() - Custom function (top 2 amounts per group):")
top_2_per_group = transactions.groupby('status').apply(
  lambda x: x.nlargest(2, 'amount'), include_groups=False
).reset_index(drop=True)
print(top_2_per_group)
print()

# 7. cumsum() / cumcount() - Cumulative operations within groups
print("7. cumsum() - Running total within each group:")
transactions['cumsum_in_group'] = transactions.groupby('status')['amount'].cumsum()
transactions['row_num_in_group'] = transactions.groupby('status').cumcount() + 1
print(transactions[['status', 'amount', 'cumsum_in_group', 'row_num_in_group']])
print()

# 8. first() / last() / nth() - Get specific rows per group
print("8. first(), last(), nth() - Get specific rows per group:")
print("First row per group:")
print(transactions.groupby('status').first())
print("\nLast row per group:")
print(transactions.groupby('status').last())
print("\nSecond row per group (0-indexed):")
print(transactions.groupby('status').nth(1))
print()

# 9. size() vs count() - Counting rows vs non-null values
print("9. size() vs count():")
print("size() - Number of rows per group:")
print(transactions.groupby('status').size())
print("\ncount() - Non-null values per column per group:")
print(transactions.groupby('status').count())
print()

# 10. Named aggregation with multiple columns
print("10. Named aggregation - Multiple stats with custom names:")
summary = transactions.groupby('status').agg(
  total_amount=('amount', 'sum'),
  avg_amount=('amount', 'mean'),
  min_amount=('amount', 'min'),
  max_amount=('amount', 'max'),
  num_transactions=('amount', 'count')
)
print(summary)
