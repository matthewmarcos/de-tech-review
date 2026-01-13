"""
Question: datetime - Timezone Conversion
Difficulty: Medium
Time: 2 minutes
"""

import pandas as pd

print("="*70)
print("QUESTION: tz_localize() vs tz_convert()")
print("="*70)
print()
print("What is the difference between tz_localize() and tz_convert()?")
print()
print("Options:")
print("  A) They are interchangeable; both convert timezones")
print("  B) tz_localize() assigns timezone to naive datetime; tz_convert() changes existing timezone")
print("  C) tz_localize() is for Series; tz_convert() is for DataFrames")
print("  D) tz_localize() converts to local time; tz_convert() converts to UTC")
print()

# Sample data
naive_dt = pd.Timestamp('2024-01-15 14:30:00')
print(f"Naive datetime: {naive_dt}")
print(f"Has timezone? {naive_dt.tz}")
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: tz_localize() assigns timezone to naive datetime;
tz_convert() changes existing timezone

tz_localize():
- Used on NAIVE (timezone-unaware) datetimes
- "This datetime IS in timezone X"
- Does NOT change the time values
- Example: 14:30 naive -> 14:30 UTC

tz_convert():
- Used on AWARE (timezone-aware) datetimes
- "Convert this datetime TO timezone X"
- CHANGES the time values to match new timezone
- Example: 14:30 UTC -> 09:30 EST (5 hours difference)

Workflow:
1. Parse naive datetime
2. tz_localize() to assign original timezone
3. tz_convert() to convert to target timezone

Why other answers are wrong:
- A) They serve different purposes and are NOT interchangeable
- C) Both work on Series and individual Timestamps
- D) They don't have this specific behavior

COMMON GOTCHA: Using tz_convert() on naive datetime raises an error!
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
print("1. Start with naive datetime:")
naive = pd.Timestamp('2024-01-15 14:30:00')
print(f"   {naive} (tz: {naive.tz})")
print()
print("2. tz_localize() - assign timezone (same time, now aware):")
utc_time = naive.tz_localize('UTC')
print(f"   {utc_time}")
print()
print("3. tz_convert() - convert to different timezone (time changes):")
ny_time = utc_time.tz_convert('America/New_York')
print(f"   {ny_time}")
print()
print("Note: 14:30 UTC = 09:30 New York (5 hour difference)")
