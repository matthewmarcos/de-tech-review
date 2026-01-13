"""
Question: pandas - apply vs map
Difficulty: Medium
Time: 2 minutes
"""

import pandas as pd

# Load data
users = pd.read_csv('../../data/users.csv')

print("="*70)
print("QUESTION: apply() vs map()")
print("="*70)
print()
print("When should you use .map() vs .apply() on a pandas Series?")
print()
print("Options:")
print("  A) map() for dictionaries/functions, apply() only for DataFrames")
print("  B) map() is element-wise only, apply() can access the whole Series")
print("  C) They are completely interchangeable for Series operations")
print("  D) map() is deprecated, always use apply()")
print()

# Show relevant data
print("Data preview:")
print(users[['user_id', 'country', 'platform']])
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: map() is element-wise only, apply() can access the whole Series

Key differences:
- map(): Operates element-by-element, accepts dict, Series, or function
- apply(): Can access the entire Series/DataFrame, more flexible but slower

When to use map():
- Replacing values with a dictionary: series.map({'old': 'new'})
- Simple element-wise transformations: series.map(lambda x: x.upper())
- When you have a lookup dictionary or Series

When to use apply():
- When you need access to the entire object
- For DataFrame row/column operations
- For complex transformations

Performance note:
- map() is generally faster for simple operations
- For element-wise operations, prefer map() over apply()

Why other answers are wrong:
- A) apply() works on both Series and DataFrames
- C) Not interchangeable - apply() can do more, map() is simpler/faster
- D) map() is NOT deprecated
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
print("Using map() with a dictionary:")
country_names = {'DE': 'Germany', 'US': 'United States', 'FR': 'France',
                 'UK': 'United Kingdom', 'ES': 'Spain'}
print(users['country'].map(country_names))
print()
print("Using apply() with a function:")
print(users['country'].apply(lambda x: f"Country: {x}"))
