"""
Question: datetime - Resampling
Difficulty: Medium
Time: 2 minutes
"""

import pandas as pd

# Load data
transactions = pd.read_csv('../../data/transactions.csv')
transactions['timestamp'] = pd.to_datetime(transactions['timestamp'])
transactions = transactions.set_index('timestamp')

print("="*70)
print("QUESTION: Resampling Time Series")
print("="*70)
print()
print("How do you resample time series data to DAILY frequency?")
print()
print("Options:")
print("  A) df.resample('D')")
print("  B) df.resample('daily')")
print("  C) df.group_by_date('D')")
print("  D) df.frequency('D')")
print()

# Show relevant data
print("Data preview (datetime index):")
print(transactions[['amount', 'status']].head())
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "A"
EXPLANATION = """
The correct answer is A: df.resample('D')

Common frequency codes:
- 'D'  : Daily
- 'W'  : Weekly
- 'M'  : Month end
- 'MS' : Month start
- 'Q'  : Quarter end
- 'Y'  : Year end
- 'H'  : Hourly
- 'T' or 'min' : Minute
- 'S'  : Second

Using resample():
- Requires a datetime index (use set_index first)
- Returns a Resampler object (like groupby)
- Must apply aggregation: .sum(), .mean(), .count(), etc.

Example:
  df.resample('D').sum()      # Daily sum
  df.resample('W').mean()     # Weekly average
  df.resample('M').count()    # Monthly count

Why other answers are wrong:
- B) 'daily' is not a valid frequency code; use 'D'
- C) No group_by_date() method exists
- D) No frequency() method for resampling

COMMON GOTCHA: Not knowing the frequency code syntax!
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
print("Daily sum of amounts:")
print(transactions['amount'].resample('D').sum())
print()
print("Daily count of transactions:")
print(transactions['amount'].resample('D').count())
