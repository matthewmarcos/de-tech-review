"""
pandas - NaN Behavior in Boolean Filtering

Difficulty: Medium | Time: 2 minutes

When you filter with df[df['amount'] > 50] and 'amount' contains NaN:
Rows with NaN are EXCLUDED from the result.

Why this happens:
- Any comparison with NaN returns False (even NaN == NaN is False)
- NaN > 50 evaluates to False
- NaN < 50 evaluates to False
- NaN == 50 evaluates to False
- Therefore, NaN rows are automatically filtered out

This is consistent with IEEE 754 floating-point standard behavior.

Common misconceptions:
- NaN comparisons do NOT raise an error; they just return False
- NaN is NOT treated as 0; it's treated as "unknown"

Common gotcha: Expecting NaN to pass through filters or assuming it equals 0!

If you need to include NaN rows:
    df[(df['amount'] > 50) | df['amount'].isna()]
"""

import pandas as pd

# Load data
transactions = pd.read_csv('../../data/transactions.csv')

print("Transaction amounts (note any NaN values):")
print(transactions[['transaction_id', 'amount', 'status']])
print()

print(f"Original data count: {len(transactions)}")
print(f"After df[df['amount'] > 50]: {len(transactions[transactions['amount'] > 50])}")
print()

# Filter where amount > 50
print("Rows where amount > 50:")
print(transactions[transactions['amount'] > 50][['transaction_id', 'amount']])
print()
print("Note: Any NaN amounts are NOT in the result (NaN > 50 is False)")
