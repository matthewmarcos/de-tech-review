"""
pandas - fillna and dropna

Difficulty: Easy | Time: 2 minutes

Both of these syntaxes work for filling NaN values:
    transactions['amount'].fillna(0)          # Returns a Series
    transactions.fillna({'amount': 0})        # Returns entire DataFrame

CRITICAL: Neither modifies the original DataFrame in place!

To actually modify the data, you must either:
1. Assign the result back:
   transactions['amount'] = transactions['amount'].fillna(0)

2. Use inplace=True (deprecated, avoid this):
   transactions['amount'].fillna(0, inplace=True)

Syntax comparison:
- fillna(value) on a Series: Returns Series with filled values
- fillna(dict) on a DataFrame: Returns DataFrame with filled values

Common gotcha: Forgetting to assign the result back is a VERY common mistake!
fillna() returns a new object - the original remains unchanged.

Note: inplace=True is being deprecated in favor of explicit assignment.
"""

import pandas as pd

# Load data
transactions = pd.read_csv('../../data/transactions.csv')

print("Original DataFrame (note any NaN in amount):")
print(transactions[['transaction_id', 'amount', 'status']])
print()

# Fill NaN values (with assignment)
transactions_filled = transactions.copy()
transactions_filled['amount'] = transactions_filled['amount'].fillna(0)

print("After fillna(0) on 'amount' column:")
print(transactions_filled[['transaction_id', 'amount', 'status']])
