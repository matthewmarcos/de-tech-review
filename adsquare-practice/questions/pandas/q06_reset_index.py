"""
Question: pandas - reset_index
Difficulty: Easy
Time: 2 minutes
"""

import pandas as pd

# Load data
users = pd.read_csv('../../data/users.csv')

print("="*70)
print("QUESTION: reset_index() Behavior")
print("="*70)
print()
print("What does df.reset_index() return WITHOUT the drop=True parameter?")
print()
print("Options:")
print("  A) The same DataFrame with a new sequential index")
print("  B) The DataFrame with the old index added as a new column")
print("  C) Raises an error if the index has no name")
print("  D) Returns None (modifies in place by default)")
print()

# Show relevant data
print("DataFrame with custom index:")
indexed_df = users.set_index('country')
print(indexed_df.head())
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: The DataFrame with the old index added as a new column

What reset_index() does by default:
1. Moves the current index to become a regular column
2. Creates a new default integer index (0, 1, 2, ...)
3. Returns a NEW DataFrame (doesn't modify in place)

The drop parameter:
- drop=False (default): Old index becomes a column
- drop=True: Old index is discarded entirely

Why other answers are wrong:
- A) Index IS reset to sequential, but old index also becomes a column
- C) Works fine even if index has no name (column will be named 'index')
- D) Returns a new DataFrame, doesn't modify in place (unless inplace=True)

COMMON GOTCHA: Not knowing that reset_index() preserves the old index as a column!
If you want to discard the old index, use drop=True.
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
print("Before reset_index():")
indexed_df = users.set_index('country')
print(indexed_df.head(3))
print()
print("After reset_index() (without drop=True):")
print(indexed_df.reset_index().head(3))
print()
print("After reset_index(drop=True):")
print(indexed_df.reset_index(drop=True).head(3))
