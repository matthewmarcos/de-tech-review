"""
pandas - read_csv Optimization for Large Files

Difficulty: Medium | Time: 2 minutes

Memory optimization techniques for pd.read_csv():

1. dtype parameter:
   - Avoids expensive automatic type inference
   - Can specify smaller types: int32 instead of int64
   - Example: dtype={'user_id': 'int32', 'country': 'category'}

2. usecols parameter:
   - Only loads columns you need
   - Reduces memory AND speeds up reading
   - Example: usecols=['user_id', 'amount', 'status']

3. chunksize parameter:
   - Returns an iterator instead of loading all at once
   - Process data in batches
   - Example: for chunk in pd.read_csv('file.csv', chunksize=10000):

Other optimization techniques:
- parse_dates: Specify date columns upfront
- nrows: Read only first N rows for testing
- low_memory=True: (default) Use less memory but slower type inference
- Use category dtype for low-cardinality string columns

Common gotcha: Loading everything without optimization, then running out of memory!
"""

import pandas as pd

# Demonstrate optimized read_csv usage
print("Optimized read_csv example:")
print()

# Read with specific dtypes and only needed columns
df = pd.read_csv(
  '../../data/users.csv',
  usecols=['user_id', 'country', 'age'],  # Only needed columns
  dtype={
    'user_id': 'int32',                    # Smaller int type
    'country': 'category',                 # Category for low cardinality
    'age': 'int32'
  }
)

print("Loaded with optimized dtypes:")
print(df)
print()
print("Data types:")
print(df.dtypes)
print()
print("Memory usage:")
print(df.memory_usage(deep=True))
