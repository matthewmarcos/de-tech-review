"""
Question: pandas - Boolean Filtering
Difficulty: Easy
Time: 2 minutes
"""

import pandas as pd

# Load data
users = pd.read_csv('../../data/users.csv')

print("="*70)
print("QUESTION: Boolean Filtering Syntax")
print("="*70)
print()
print("What is the correct syntax for filtering users from Germany (DE)")
print("with age greater than 30?")
print()
print("Options:")
print("  A) users[users['country'] == 'DE' and users['age'] > 30]")
print("  B) users[(users['country'] == 'DE') & (users['age'] > 30)]")
print("  C) users.filter(country='DE', age__gt=30)")
print("  D) users.where(country='DE').where(age > 30)")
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
The correct answer is B: users[(users['country'] == 'DE') & (users['age'] > 30)]

Why B is correct:
- Uses & (bitwise AND) operator, not 'and' (logical AND)
- Each condition is wrapped in parentheses (required for operator precedence)
- This is the standard pandas boolean indexing syntax

Why other answers are wrong:
- A) Uses 'and' instead of '&'. This raises a ValueError because pandas can't
     determine the truth value of a Series. 'and' works on scalars, not arrays.
- C) .filter() doesn't work this way. It's used for filtering columns by name
     or regex, not for row filtering by condition.
- D) .where() replaces values that DON'T match the condition with NaN,
     it doesn't filter rows. Also, the syntax is incorrect.

COMMON GOTCHA: Using 'and' instead of '&' is one of the most common pandas mistakes!
The '&' operator is required because it works element-wise on arrays/Series.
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
result = users[(users['country'] == 'DE') & (users['age'] > 30)]
print("users[(users['country'] == 'DE') & (users['age'] > 30)]")
print(result)
