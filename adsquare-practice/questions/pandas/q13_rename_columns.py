"""
Question: pandas - Renaming Columns
Difficulty: Easy
Time: 2 minutes
"""

import pandas as pd

# Load data
users = pd.read_csv('../../data/users.csv')

print("="*70)
print("QUESTION: Renaming Columns")
print("="*70)
print()
print("How do you rename the column 'signup_date' to 'registration_date'?")
print()
print("Options:")
print("  A) users.rename({'signup_date': 'registration_date'})")
print("  B) users.rename(columns={'signup_date': 'registration_date'})")
print("  C) users.columns['signup_date'] = 'registration_date'")
print("  D) users.set_column_name('signup_date', 'registration_date')")
print()

# Show relevant data
print("Current columns:")
print(users.columns.tolist())
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: users.rename(columns={'signup_date': 'registration_date'})

Why B is correct:
- rename() requires specifying whether you're renaming 'columns' or 'index'
- Uses a dictionary mapping: {old_name: new_name}
- Returns a new DataFrame (unless inplace=True or assigned back)

Why other answers are wrong:
- A) Missing 'columns=' parameter - rename() doesn't know what to rename
- C) Invalid syntax - columns is an Index object, not a dict
- D) No such method exists in pandas

Alternative ways to rename columns:
- df.columns = ['new_name1', 'new_name2', ...]  # Replace all
- df.columns = df.columns.str.replace('old', 'new')  # Pattern-based

COMMON GOTCHA:
1. Forgetting columns= parameter
2. Forgetting to assign result back or use inplace=True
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
print("Before rename:")
print(users.columns.tolist())
print()
print("After rename:")
renamed = users.rename(columns={'signup_date': 'registration_date'})
print(renamed.columns.tolist())
