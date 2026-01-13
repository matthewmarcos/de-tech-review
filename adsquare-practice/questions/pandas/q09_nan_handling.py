"""
Question: pandas - NaN in Boolean Filtering
Difficulty: Medium
Time: 2 minutes
"""

import pandas as pd

# Load data
transactions = pd.read_csv('../../data/transactions.csv')

print("="*70)
print("QUESTION: NaN Behavior in Filtering")
print("="*70)
print()
print("What happens when you filter df[df['amount'] > 50] if 'amount' contains NaN?")
print()
print("Options:")
print("  A) Rows with NaN are included in the result")
print("  B) Rows with NaN are EXCLUDED from the result")
print("  C) Raises a ValueError due to NaN comparison")
print("  D) NaN values are treated as 0 in the comparison")
print()

# Show relevant data
print("Transaction amounts (note the NaN):")
print(transactions[['transaction_id', 'amount', 'status']])
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: Rows with NaN are EXCLUDED from the result

Why this happens:
- Any comparison with NaN returns False (even NaN == NaN is False)
- NaN > 50 evaluates to False
- NaN < 50 evaluates to False
- NaN == 50 evaluates to False
- Therefore, NaN rows are automatically filtered out

This is consistent with IEEE 754 floating-point standard behavior.

Why other answers are wrong:
- A) NaN comparisons return False, so they're excluded
- C) No error is raised; NaN comparison just returns False
- D) NaN is NOT treated as 0; it's treated as "unknown"

COMMON GOTCHA: Expecting NaN to pass through filters or assuming it equals 0!
If you need to include NaN rows, use:
  df[(df['amount'] > 50) | df['amount'].isna()]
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
print("Original data count:", len(transactions))
print("After df[df['amount'] > 50]:", len(transactions[transactions['amount'] > 50]))
print()
print("Rows where amount > 50:")
print(transactions[transactions['amount'] > 50][['transaction_id', 'amount']])
print()
print("Note: Transaction 109 (with NaN amount) is NOT in the result")
