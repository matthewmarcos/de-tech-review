"""
Question: pandas - loc, iloc, at, iat
Difficulty: Medium
Time: 2 minutes
"""

import pandas as pd

# Load data
users = pd.read_csv('../../data/users.csv')

print("="*70)
print("QUESTION: loc vs iloc vs at vs iat")
print("="*70)
print()
print("When do you use .loc, .iloc, .at, and .iat?")
print()
print("Options:")
print("  A) loc=rows only, iloc=columns only, at=both, iat=scalar")
print("  B) loc=label-based, iloc=integer-based, at=single label, iat=single integer")
print("  C) All four are interchangeable for most operations")
print("  D) at/iat are deprecated; use only loc/iloc")
print()

# Show relevant data
print("Data preview:")
print(users)
print(f"\nIndex: {users.index.tolist()}")
print(f"Columns: {users.columns.tolist()}")
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: loc=label-based, iloc=integer-based, at=single label, iat=single integer

Quick reference:
- .loc[row_label, col_label]  - Label-based indexing
- .iloc[row_int, col_int]     - Integer position-based indexing
- .at[row_label, col_label]   - Fast scalar access by label
- .iat[row_int, col_int]      - Fast scalar access by integer position

When to use each:
- loc: When you have row/column labels (names)
- iloc: When you have integer positions (0, 1, 2...)
- at: Fast access to single value by label
- iat: Fast access to single value by position

Why other answers are wrong:
- A) Both loc and iloc can access rows AND columns
- C) They are NOT interchangeable - different indexing semantics
- D) at/iat are NOT deprecated; they're optimized for scalar access

COMMON GOTCHA: Using iloc with column names instead of column positions!
"""

# Check answer
input("Press ENTER to see solution...")
print()
print("="*70)
print("SOLUTION")
print("="*70)
print(f"Correct Answer: {CORRECT_ANSWER}")
print()
print("Explanation:")
print(EXPLANATION)
print()
print("Demonstration:")
print()
print("Using .loc (label-based):")
print(f"  users.loc[0, 'country'] = '{users.loc[0, 'country']}'")
print()
print("Using .iloc (integer position-based):")
print(f"  users.iloc[0, 1] = '{users.iloc[0, 1]}'")
print()
print("Using .at (fast scalar by label):")
print(f"  users.at[0, 'country'] = '{users.at[0, 'country']}'")
print()
print("Using .iat (fast scalar by position):")
print(f"  users.iat[0, 1] = '{users.iat[0, 1]}'")
