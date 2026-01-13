"""
Question: datetime - The .dt Accessor
Difficulty: Easy
Time: 2 minutes
"""

import pandas as pd

# Load data
transactions = pd.read_csv('../../data/transactions.csv')
transactions['timestamp'] = pd.to_datetime(transactions['timestamp'])

print("="*70)
print("QUESTION: What Does .dt Accessor Do?")
print("="*70)
print()
print("What is the purpose of the .dt accessor in pandas?")
print()
print("Options:")
print("  A) Converts column to datetime type")
print("  B) Provides access to datetime properties on a Series")
print("  C) Formats datetime for display")
print("  D) Calculates time differences")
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
The correct answer is B: Provides access to datetime properties on a Series

The .dt accessor:
- Works on datetime-type Series (not individual values)
- Gives access to datetime components and methods
- Similar to .str accessor for string operations

Properties available via .dt:
- .dt.year, .dt.month, .dt.day
- .dt.hour, .dt.minute, .dt.second, .dt.microsecond
- .dt.dayofweek, .dt.dayofyear
- .dt.quarter
- .dt.date, .dt.time
- .dt.tz (timezone)

Methods available via .dt:
- .dt.strftime('%Y-%m-%d')  # Format as string
- .dt.tz_localize()
- .dt.tz_convert()
- .dt.normalize()  # Set time to midnight
- .dt.floor(), .dt.ceil(), .dt.round()

Why other answers are wrong:
- A) pd.to_datetime() converts to datetime type
- C) .dt.strftime() formats, but .dt itself provides access
- D) Subtraction calculates differences, not .dt

COMMON GOTCHA: Trying to use .year directly on Series without .dt!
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
ts = transactions['timestamp']
print("Various .dt properties:")
print(f"  .dt.year:      {ts.dt.year.tolist()[:3]}...")
print(f"  .dt.month:     {ts.dt.month.tolist()[:3]}...")
print(f"  .dt.day:       {ts.dt.day.tolist()[:3]}...")
print(f"  .dt.dayofweek: {ts.dt.dayofweek.tolist()[:3]}...")
print(f"  .dt.hour:      {ts.dt.hour.tolist()[:3]}...")
print()
print("Using .dt.strftime():")
print(transactions['timestamp'].dt.strftime('%A, %B %d, %Y').head())
