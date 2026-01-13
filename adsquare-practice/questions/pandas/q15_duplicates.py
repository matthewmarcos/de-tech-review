"""
Question: pandas - Handling Duplicates
Difficulty: Easy
Time: 2 minutes
"""

import pandas as pd

# Load data
users = pd.read_csv('../../data/users.csv')

print("="*70)
print("QUESTION: Removing Duplicate Rows")
print("="*70)
print()
print("How do you remove duplicate rows, keeping only the FIRST occurrence?")
print()
print("Options:")
print("  A) users.duplicated(keep='first')")
print("  B) users.drop_duplicates(keep='first')")
print("  C) users.remove_duplicates()")
print("  D) users[~users.duplicated()]")
print()

# Create sample data with duplicates
print("Sample data with duplicates (by country):")
sample = pd.DataFrame({
    'country': ['DE', 'US', 'DE', 'FR', 'US'],
    'value': [1, 2, 3, 4, 5]
})
print(sample)
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: users.drop_duplicates(keep='first')

Key distinction:
- duplicated(): Returns boolean Series (True for duplicates)
- drop_duplicates(): Returns DataFrame with duplicates REMOVED

The 'keep' parameter:
- keep='first' (default): Keep first occurrence, drop later ones
- keep='last': Keep last occurrence, drop earlier ones
- keep=False: Drop ALL duplicates (even first occurrence)

Why other answers are wrong:
- A) duplicated() returns a boolean mask, not the filtered DataFrame
- C) No method called remove_duplicates() exists
- D) This WORKS but is more verbose; B is the direct approach

Note: D is technically correct too, but B is the canonical way.
For the quiz, if both B and D are options, choose B as it's more direct.

COMMON GOTCHA: Confusing duplicated() (returns mask) with drop_duplicates() (returns DataFrame)!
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
print("Original data:")
print(sample)
print()
print("duplicated() - returns boolean mask:")
print(sample.duplicated(subset=['country'], keep='first'))
print()
print("drop_duplicates() - returns filtered DataFrame:")
print(sample.drop_duplicates(subset=['country'], keep='first'))
