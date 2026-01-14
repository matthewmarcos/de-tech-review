"""
pandas - Renaming Columns

Difficulty: Easy | Time: 2 minutes

Correct syntax for renaming columns:
    users.rename(columns={'signup_date': 'registration_date'})

Key points:
- rename() requires specifying whether you're renaming 'columns' or 'index'
- Uses a dictionary mapping: {old_name: new_name}
- Returns a new DataFrame (unless inplace=True or assigned back)

Why other approaches fail:
- Missing 'columns=' parameter: rename() doesn't know what to rename
- df.columns['name'] = 'new': Invalid syntax, columns is an Index object
- set_column_name(): No such method exists in pandas

Alternative ways to rename columns:
- df.columns = ['new_name1', 'new_name2', ...]  # Replace all at once
- df.columns = df.columns.str.replace('old', 'new')  # Pattern-based

Common gotchas:
1. Forgetting columns= parameter
2. Forgetting to assign result back or use inplace=True
"""

import pandas as pd

# Load data
users = pd.read_csv('../../data/users.csv')

print("Before rename:")
print(users.columns.tolist())
print()

# Rename column using rename()
renamed = users.rename(columns={'signup_date': 'registration_date'})

print("After rename:")
print(renamed.columns.tolist())
print()

print("Renamed DataFrame:")
print(renamed.head())
