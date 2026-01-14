"""
pandas - pivot() vs pivot_table()

Difficulty: Medium | Time: 2 minutes

When you MUST use pivot_table() instead of pivot():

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

Common gotcha: Using pivot() with data that has duplicates - it will raise:
"ValueError: Index contains duplicate entries, cannot reshape"
"""

import pandas as pd

# Load data
events = pd.read_csv('../../data/events.csv')

print("Events data (note: some users have multiple events):")
print(events[['user_id', 'event_type', 'device_type']])
print()

# Using pivot_table() with aggregation (handles duplicates)
print("pivot_table() counting events per user per event_type:")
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
