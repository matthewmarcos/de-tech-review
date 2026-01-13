"""
Question: datetime - Date Filtering
Difficulty: Easy
Time: 2 minutes
"""

import pandas as pd

# Load data
transactions = pd.read_csv('../../data/transactions.csv')
transactions['timestamp'] = pd.to_datetime(transactions['timestamp'])

print("="*70)
print("QUESTION: Filtering by Date Range")
print("="*70)
print()
print("How do you filter rows where the date is in June 2024?")
print()
print("Options:")
print("  A) df[df['timestamp'].month == 6]")
print("  B) df[(df['timestamp'] >= '2024-06-01') & (df['timestamp'] < '2024-07-01')]")
print("  C) df[df['timestamp'].dt.month == 6]")
print("  D) Both B and C are correct")
print()

# Show relevant data
print("Data preview:")
print(transactions[['transaction_id', 'timestamp']].head())
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "D"
EXPLANATION = """
The correct answer is D: Both B and C are correct

Method B - Date range comparison:
  df[(df['timestamp'] >= '2024-06-01') & (df['timestamp'] < '2024-07-01')]
  - Uses string comparison (pandas auto-converts)
  - Explicit date range
  - Works for any date range

Method C - Extract month with .dt accessor:
  df[df['timestamp'].dt.month == 6]
  - Uses .dt accessor to get month
  - Simpler for monthly filtering
  - Note: Would include June from ANY year

Key consideration:
- Method B is more precise (specific year AND month)
- Method C is simpler but may include other years

Why A is wrong:
- Missing .dt accessor! Series doesn't have .month directly.
- df['timestamp'].month raises AttributeError

COMMON GOTCHA: Forgetting .dt accessor for datetime Series operations!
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
print("Method B - Date range:")
result_b = transactions[(transactions['timestamp'] >= '2024-06-01') &
                         (transactions['timestamp'] < '2024-07-01')]
print(result_b[['transaction_id', 'timestamp']])
print()
print("Method C - Month extraction:")
result_c = transactions[transactions['timestamp'].dt.month == 6]
print(result_c[['transaction_id', 'timestamp']])
