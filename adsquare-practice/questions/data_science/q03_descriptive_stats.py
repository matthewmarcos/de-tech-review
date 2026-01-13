"""
Question: Data Science - Descriptive Statistics
Difficulty: Easy
Time: 2 minutes
"""

import pandas as pd

# Load data
users = pd.read_csv('../../data/users.csv')

print("="*70)
print("QUESTION: Summary Statistics")
print("="*70)
print()
print("How do you get summary statistics (count, mean, std, min, max, quartiles)")
print("for a DataFrame?")
print()
print("Options:")
print("  A) df.summary()")
print("  B) df.describe()")
print("  C) df.statistics()")
print("  D) df.info()")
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
The correct answer is B: df.describe()

df.describe() returns:
- count: Number of non-null values
- mean: Average value
- std: Standard deviation
- min: Minimum value
- 25%: First quartile (25th percentile)
- 50%: Median (50th percentile)
- 75%: Third quartile (75th percentile)
- max: Maximum value

Options:
- describe(): Numeric columns only (default)
- describe(include='all'): All columns including categorical
- describe(include=['object']): Only string columns
- describe(percentiles=[.1, .9]): Custom percentiles

df.info() returns:
- Column names, data types, non-null counts, memory usage
- NOT the same as describe()!

Why other answers are wrong:
- A) No summary() method exists in pandas
- C) No statistics() method exists
- D) info() shows structure, not summary statistics

COMMON GOTCHA: Confusing describe() (stats) with info() (structure)!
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
print("df.describe() output:")
print(users.describe())
print()
print("df.describe(include='all') output:")
print(users.describe(include='all'))
