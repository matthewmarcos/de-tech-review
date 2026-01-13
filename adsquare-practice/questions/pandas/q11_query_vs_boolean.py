"""
Question: pandas - query() vs Boolean Indexing
Difficulty: Easy
Time: 2 minutes
"""

import pandas as pd

# Load data
users = pd.read_csv('../../data/users.csv')

print("="*70)
print("QUESTION: query() vs Boolean Indexing")
print("="*70)
print()
print("What is the difference between df.query() and df[boolean_mask]?")
print()
print("Options:")
print("  A) query() is faster for all operations")
print("  B) query() uses string expressions, df[] uses boolean Series")
print("  C) query() can only filter one column at a time")
print("  D) df[] is deprecated in favor of query()")
print()

# Show relevant data
print("Data preview:")
print(users)
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: query() uses string expressions, df[] uses boolean Series

Key differences:
- df.query('country == "DE" and age > 30')  # String expression
- df[(df['country'] == 'DE') & (df['age'] > 30)]  # Boolean Series

Advantages of query():
- Cleaner syntax for complex conditions
- Can use 'and/or' instead of '&/|'
- Can reference local variables with @variable
- Often faster for larger DataFrames (uses numexpr)

Advantages of boolean indexing (df[]):
- More explicit and Pythonic
- Easier to build conditions programmatically
- Works with any boolean Series

Why other answers are wrong:
- A) query() isn't always faster; depends on data size and numexpr
- C) query() can filter on multiple columns: query('a > 5 and b < 10')
- D) Boolean indexing is NOT deprecated

COMMON GOTCHA: Mixing up the syntax between the two methods!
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
print("Using query():")
print(users.query('country == "DE" and age > 30'))
print()
print("Using boolean indexing:")
print(users[(users['country'] == 'DE') & (users['age'] > 30)])
