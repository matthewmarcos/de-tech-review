"""
pandas - Handling Duplicates

Difficulty: Easy | Time: 2 minutes

Key distinction:
- duplicated(): Returns boolean Series (True for duplicates)
- drop_duplicates(): Returns DataFrame with duplicates REMOVED

Correct way to remove duplicates, keeping first occurrence:
    df.drop_duplicates(keep='first')

The 'keep' parameter:
- keep='first' (default): Keep first occurrence, drop later ones
- keep='last': Keep last occurrence, drop earlier ones
- keep=False: Drop ALL duplicates (even first occurrence)

Why other approaches are wrong:
- duplicated() returns a boolean mask, not the filtered DataFrame
- remove_duplicates() doesn't exist as a method

Note: df[~df.duplicated()] also works but is more verbose than drop_duplicates().

Common gotcha: Confusing duplicated() (returns mask) with drop_duplicates() (returns DataFrame)!
"""

import pandas as pd

# Create sample data with duplicates
sample = pd.DataFrame({
  'country': ['DE', 'US', 'DE', 'FR', 'US'],
  'value': [1, 2, 3, 4, 5]
})

print("Original data with duplicates (by country):")
print(sample)
print()

# duplicated() - returns boolean mask
print("duplicated() - returns boolean mask:")
print(sample.duplicated(subset=['country'], keep='first'))
print()

# drop_duplicates() - returns filtered DataFrame
print("drop_duplicates() - returns filtered DataFrame:")
print(sample.drop_duplicates(subset=['country'], keep='first'))
