"""
Question: datetime - Date Arithmetic
Difficulty: Easy
Time: 2 minutes
"""

import pandas as pd

# Load data
transactions = pd.read_csv('../../data/transactions.csv')
transactions['timestamp'] = pd.to_datetime(transactions['timestamp'])

print("="*70)
print("QUESTION: Adding Days to Date Column")
print("="*70)
print()
print("How do you add 7 days to a datetime column?")
print()
print("Options:")
print("  A) df['date'] + 7")
print("  B) df['date'] + pd.Timedelta(days=7)")
print("  C) df['date'].add_days(7)")
print("  D) pd.date_add(df['date'], 7)")
print()

# Show relevant data
print("Data preview:")
print(transactions[['transaction_id', 'timestamp']].head())
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: df['date'] + pd.Timedelta(days=7)

Ways to add time to datetime:
1. pd.Timedelta(days=7)
2. pd.Timedelta('7 days')
3. pd.Timedelta('7D')
4. pd.DateOffset(days=7)
5. datetime.timedelta(days=7)  # from datetime module

Timedelta creation:
- pd.Timedelta(days=7, hours=3, minutes=30)
- pd.Timedelta('7 days 3 hours 30 minutes')
- pd.Timedelta(seconds=3600)  # 1 hour

Why other answers are wrong:
- A) Adding integer 7 doesn't work; need Timedelta object
- C) No add_days() method exists
- D) No pd.date_add() function exists

For subtraction:
- df['date'] - pd.Timedelta(days=7)
- Or subtract two datetime columns to get Timedelta

COMMON GOTCHA: Trying to add a plain integer to datetime!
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
print("Original dates:")
print(transactions['timestamp'].head())
print()
print("After adding 7 days:")
print((transactions['timestamp'] + pd.Timedelta(days=7)).head())
print()
print("Difference between two dates:")
print(transactions['timestamp'].iloc[1] - transactions['timestamp'].iloc[0])
