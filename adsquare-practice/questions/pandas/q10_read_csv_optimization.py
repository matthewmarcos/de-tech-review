"""
Question: pandas - read_csv Optimization
Difficulty: Medium
Time: 2 minutes
"""

import pandas as pd

print("="*70)
print("QUESTION: Optimizing Large CSV Reads")
print("="*70)
print()
print("How can you reduce memory usage when reading a CSV with 1 million rows?")
print("Select the BEST combination of techniques.")
print()
print("Options:")
print("  A) Use chunksize parameter to read in batches")
print("  B) Specify dtype parameter to avoid automatic type inference")
print("  C) Use usecols to only load needed columns")
print("  D) All of the above are valid optimization techniques")
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "D"
EXPLANATION = """
The correct answer is D: All of the above are valid optimization techniques

Memory optimization techniques for pd.read_csv():

1. dtype parameter (B):
   - Avoids expensive automatic type inference
   - Can specify smaller types: int32 instead of int64
   - Example: dtype={'user_id': 'int32', 'country': 'category'}

2. usecols parameter (C):
   - Only loads columns you need
   - Reduces memory AND speeds up reading
   - Example: usecols=['user_id', 'amount', 'status']

3. chunksize parameter (A):
   - Returns an iterator instead of loading all at once
   - Process data in batches
   - Example: for chunk in pd.read_csv('file.csv', chunksize=10000):

Other optimization techniques:
- parse_dates: Specify date columns upfront
- nrows: Read only first N rows for testing
- low_memory=True: (default) Use less memory but slower type inference
- Use category dtype for low-cardinality string columns

COMMON GOTCHA: Loading everything without optimization, then running out of memory!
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
print("Optimized read_csv example:")
print("""
# Instead of:
df = pd.read_csv('large_file.csv')

# Use:
df = pd.read_csv(
    'large_file.csv',
    usecols=['user_id', 'amount', 'status'],  # Only needed columns
    dtype={
        'user_id': 'int32',                    # Smaller int type
        'status': 'category'                   # Category for low cardinality
    },
    parse_dates=['timestamp']                  # Parse dates upfront
)
""")
