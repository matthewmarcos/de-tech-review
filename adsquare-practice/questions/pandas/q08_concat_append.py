"""
Question: pandas - concat vs append
Difficulty: Easy
Time: 2 minutes
"""

import pandas as pd

# Load data
users = pd.read_csv('../../data/users.csv')

print("="*70)
print("QUESTION: Stacking DataFrames in pandas 2.0+")
print("="*70)
print()
print("What is the recommended way to stack DataFrames vertically in pandas 2.0+?")
print()
print("Options:")
print("  A) df1.append(df2)")
print("  B) pd.concat([df1, df2])")
print("  C) df1.stack(df2)")
print("  D) pd.merge(df1, df2, how='vertical')")
print()

# Show relevant data
print("DataFrame 1 (German users):")
df1 = users[users['country'] == 'DE']
print(df1)
print()
print("DataFrame 2 (US users):")
df2 = users[users['country'] == 'US']
print(df2)
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: pd.concat([df1, df2])

Why B is correct:
- pd.concat() is the standard, recommended way to combine DataFrames
- Works for both vertical (axis=0, default) and horizontal (axis=1) stacking
- Takes a list of DataFrames, can combine many at once

Why other answers are wrong:
- A) df.append() was DEPRECATED in pandas 1.4 and REMOVED in pandas 2.0
     This is a CRITICAL gotcha - using append() will raise an error!
- C) stack() is for reshaping (pivoting columns to rows), not combining DataFrames
- D) merge() is for joining on columns/keys, not vertical stacking

pd.concat() options:
- axis=0 (default): Stack vertically (rows)
- axis=1: Stack horizontally (columns)
- ignore_index=True: Reset index after concatenation

COMMON GOTCHA: Old code using .append() will break in pandas 2.0+!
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
print("pd.concat([df1, df2]):")
result = pd.concat([df1, df2])
print(result)
print()
print("With ignore_index=True:")
result = pd.concat([df1, df2], ignore_index=True)
print(result)
