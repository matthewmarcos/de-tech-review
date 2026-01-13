"""
Question: datetime - Extracting Components
Difficulty: Easy
Time: 2 minutes
"""

import pandas as pd

# Load data
transactions = pd.read_csv('../../data/transactions.csv')
transactions['timestamp'] = pd.to_datetime(transactions['timestamp'])

print("="*70)
print("QUESTION: Extracting Year from DateTime Column")
print("="*70)
print()
print("How do you extract the YEAR from a datetime column?")
print()
print("Options:")
print("  A) df['date'].year")
print("  B) df['date'].dt.year")
print("  C) df['date'].get_year()")
print("  D) pd.year(df['date'])")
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
The correct answer is B: df['date'].dt.year

The .dt accessor:
- Required to access datetime properties on a pandas Series
- Works only on datetime-typed Series
- Provides access to: year, month, day, hour, minute, second, etc.

Common .dt properties:
- .dt.year, .dt.month, .dt.day
- .dt.hour, .dt.minute, .dt.second
- .dt.dayofweek (0=Monday, 6=Sunday)
- .dt.dayofyear
- .dt.week (deprecated, use .dt.isocalendar().week)
- .dt.quarter
- .dt.date (just the date part)
- .dt.time (just the time part)

Why other answers are wrong:
- A) .year works on a single Timestamp, not a Series
- C) No get_year() method exists
- D) No pd.year() function exists

COMMON GOTCHA: Forgetting the .dt accessor when working with Series!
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
print("Using .dt.year:")
print(transactions['timestamp'].dt.year)
print()
print("Other extractions:")
print(f"Month: {transactions['timestamp'].dt.month.tolist()}")
print(f"Day: {transactions['timestamp'].dt.day.tolist()}")
print(f"Hour: {transactions['timestamp'].dt.hour.tolist()}")
