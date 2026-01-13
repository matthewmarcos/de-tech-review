"""
Question: pandas - pivot vs pivot_table
Difficulty: Medium
Time: 2 minutes
"""

import pandas as pd

# Load data
events = pd.read_csv('../../data/events.csv')

print("="*70)
print("QUESTION: pivot() vs pivot_table()")
print("="*70)
print()
print("When MUST you use pivot_table() instead of pivot()?")
print()
print("Options:")
print("  A) When you want to specify the aggregation function")
print("  B) When there are duplicate (index, column) pairs in the data")
print("  C) When you need to include margins (totals)")
print("  D) All of the above")
print()

# Show relevant data
print("Events data (note: some users have multiple events):")
print(events[['user_id', 'event_type', 'device_type']])
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "D"
EXPLANATION = """
The correct answer is D: All of the above

Why pivot_table() is needed:
1. Aggregation: pivot_table() has aggfunc parameter; pivot() has none
2. Duplicates: pivot() RAISES AN ERROR with duplicate index/column pairs
   pivot_table() aggregates them (default: mean)
3. Margins: Only pivot_table() can add row/column totals with margins=True

Key differences:
- pivot(): Simple reshaping, requires unique index/column combinations
- pivot_table(): Aggregation, handles duplicates, supports margins

When to use which:
- pivot(): Simple reshape with unique combinations
- pivot_table(): Any aggregation or when duplicates might exist

COMMON GOTCHA: Using pivot() with data that has duplicates - it will raise:
"ValueError: Index contains duplicate entries, cannot reshape"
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
print("pivot_table() with aggregation and handling duplicates:")
result = pd.pivot_table(
    events,
    values='event_id',
    index='user_id',
    columns='event_type',
    aggfunc='count',
    fill_value=0
)
print(result)
print()
print("Note: pivot() would fail here because user 1 has multiple events")
