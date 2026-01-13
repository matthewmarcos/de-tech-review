"""
Question: pandas - Merge vs Join
Difficulty: Medium
Time: 2 minutes
"""

import pandas as pd

# Load data
users = pd.read_csv('../../data/users.csv')
transactions = pd.read_csv('../../data/transactions.csv')

print("="*70)
print("QUESTION: Merge vs Join")
print("="*70)
print()
print("What is the KEY difference between df1.merge(df2) and df1.join(df2)?")
print()
print("Options:")
print("  A) merge() is for inner joins only, join() supports all join types")
print("  B) merge() joins on columns by default, join() joins on index by default")
print("  C) merge() is slower than join() for large DataFrames")
print("  D) merge() modifies df1 in place, join() returns a new DataFrame")
print()

# Show relevant data
print("users DataFrame:")
print(users.head(3))
print()
print("transactions DataFrame:")
print(transactions.head(3))
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: merge() joins on columns by default, join() joins on index by default

Key differences:
- merge(): Looks for common column names to join on (or use 'on' parameter)
- join(): Joins on the INDEX of the right DataFrame (df2) by default

Why other answers are wrong:
- A) Both support all join types (inner, outer, left, right) via 'how' parameter
- C) Performance difference isn't the key distinction; they have different
     default behaviors
- D) Neither modifies DataFrames in place by default; both return new DataFrames

When to use which:
- Use merge() when joining on column values (most common case)
- Use join() when df2 has the join key as its index

Example:
  # These are equivalent:
  users.merge(transactions, on='user_id')
  users.join(transactions.set_index('user_id'), on='user_id')

COMMON GOTCHA: Using join() when you need merge() - join() expects the right
DataFrame's index to be the join key!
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
print("Using merge() on 'user_id' column:")
result = users.merge(transactions[['user_id', 'amount']], on='user_id')
print(result.head())
