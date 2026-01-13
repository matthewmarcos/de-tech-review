"""
Question: pandas - fillna and dropna
Difficulty: Easy
Time: 2 minutes
"""

import pandas as pd

# Load data
transactions = pd.read_csv('../../data/transactions.csv')

print("="*70)
print("QUESTION: Filling NaN Values")
print("="*70)
print()
print("How do you fill NaN values in column 'amount' with 0?")
print()
print("Options:")
print("  A) transactions['amount'].fillna(0)")
print("  B) transactions.fillna({'amount': 0})")
print("  C) Both A and B work, but only B modifies the DataFrame")
print("  D) Both A and B work, but neither modifies the DataFrame in place")
print()

# Show relevant data
print("Data preview (note the NaN in amount):")
print(transactions[['transaction_id', 'amount', 'status']])
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "D"
EXPLANATION = """
The correct answer is D: Both A and B work, but neither modifies the DataFrame in place

Why D is correct:
- Both syntaxes are valid and return a Series/DataFrame with NaN filled
- NEITHER modifies the original DataFrame unless you:
  1. Assign the result back: transactions['amount'] = transactions['amount'].fillna(0)
  2. Use inplace=True: transactions['amount'].fillna(0, inplace=True)  # deprecated!

Syntax comparison:
- A) transactions['amount'].fillna(0) - Returns a Series with filled values
- B) transactions.fillna({'amount': 0}) - Returns entire DataFrame with filled values

Why other answers are wrong:
- A) and B) imply only one works - both work
- C) implies B modifies in place - it doesn't without inplace=True

COMMON GOTCHA: Forgetting to assign the result back!
This is a VERY common mistake - fillna() returns a new object.

Note: inplace=True is being deprecated in favor of explicit assignment.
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
print("Original (with NaN):")
print(transactions[['transaction_id', 'amount']].tail(3))
print()
print("After fillna (assigned back):")
transactions_copy = transactions.copy()
transactions_copy['amount'] = transactions_copy['amount'].fillna(0)
print(transactions_copy[['transaction_id', 'amount']].tail(3))
