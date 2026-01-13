"""
Question: pandas - GroupBy Aggregation
Difficulty: Medium
Time: 2 minutes
"""

import pandas as pd

# Load data
transactions = pd.read_csv('../../data/transactions.csv')

print("="*70)
print("QUESTION: GroupBy with Multiple Aggregations")
print("="*70)
print()
print("Which syntax correctly calculates BOTH sum AND mean of 'amount'")
print("grouped by 'status'?")
print()
print("Options:")
print("  A) transactions.groupby('status')['amount'].sum().mean()")
print("  B) transactions.groupby('status')['amount'].agg(['sum', 'mean'])")
print("  C) transactions.groupby('status').agg(sum='amount', mean='amount')")
print("  D) transactions.groupby('status')['amount'].aggregate(sum, mean)")
print()

# Show relevant data
print("Data preview:")
print(transactions[['status', 'amount']])
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: transactions.groupby('status')['amount'].agg(['sum', 'mean'])

Why B is correct:
- .agg() accepts a list of function names as strings
- Returns a DataFrame with 'sum' and 'mean' as columns
- Each group gets both aggregations calculated

Why other answers are wrong:
- A) .sum().mean() chains the operations - first sums by group, then takes
     the mean of those sums. This gives a single number, not both aggregations.
- C) Incorrect syntax. Named aggregation uses: .agg(sum_amount=('amount', 'sum'))
- D) Incorrect syntax. Should be strings in a list: ['sum', 'mean'], not
     bare function names separated by comma.

Alternative correct syntaxes:
- .agg({'amount': ['sum', 'mean']})  # dict syntax
- .agg(total=('amount', 'sum'), average=('amount', 'mean'))  # named agg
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
result = transactions.groupby('status')['amount'].agg(['sum', 'mean'])
print("transactions.groupby('status')['amount'].agg(['sum', 'mean'])")
print(result)
