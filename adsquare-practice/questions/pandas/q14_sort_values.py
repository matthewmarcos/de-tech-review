"""
Question: pandas - Sorting by Multiple Columns
Difficulty: Easy
Time: 2 minutes
"""

import pandas as pd

# Load data
users = pd.read_csv('../../data/users.csv')

print("="*70)
print("QUESTION: Sorting by Multiple Columns")
print("="*70)
print()
print("How do you sort by 'country' (ascending) and 'age' (descending)?")
print()
print("Options:")
print("  A) users.sort_values(['country', 'age'], ascending=False)")
print("  B) users.sort_values(['country', 'age'], ascending=[True, False])")
print("  C) users.sort_values('country').sort_values('age', ascending=False)")
print("  D) users.sort(['country', 'age'], order=['asc', 'desc'])")
print()

# Show relevant data
print("Data preview:")
print(users[['country', 'age']])
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: users.sort_values(['country', 'age'], ascending=[True, False])

Why B is correct:
- sort_values() accepts a list of columns
- ascending parameter accepts a list matching the columns
- [True, False] means: country ascending, age descending

Why other answers are wrong:
- A) ascending=False applies to ALL columns, not just age
- C) Chaining sort_values() overwrites the first sort (only age sort remains)
- D) No .sort() method with 'order' parameter exists

Key points:
- ascending can be bool (applies to all) or list (one per column)
- Default is ascending=True for all columns

COMMON GOTCHA: Using a single boolean for ascending when sorting multiple
columns with different directions!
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
print("Sorted by country (asc) and age (desc):")
result = users.sort_values(['country', 'age'], ascending=[True, False])
print(result[['country', 'age']])
