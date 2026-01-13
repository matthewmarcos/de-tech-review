"""
Question: datetime - Naive vs Aware Datetimes
Difficulty: Medium
Time: 2 minutes
"""

import pandas as pd

print("="*70)
print("QUESTION: Timezone-Naive vs Timezone-Aware")
print("="*70)
print()
print("What is a timezone-AWARE datetime?")
print()
print("Options:")
print("  A) A datetime that automatically adjusts for daylight saving time")
print("  B) A datetime that has timezone information attached")
print("  C) A datetime stored in UTC format")
print("  D) A datetime created using pd.to_datetime()")
print()

# Examples
naive = pd.Timestamp('2024-01-15 14:30:00')
aware = pd.Timestamp('2024-01-15 14:30:00', tz='UTC')

print("Examples:")
print(f"Naive: {naive} (tz: {naive.tz})")
print(f"Aware: {aware} (tz: {aware.tz})")
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: A datetime that has timezone information attached

Timezone-naive:
- No timezone information
- Just a date and time "on the wall"
- Cannot be compared accurately with aware datetimes
- Example: pd.Timestamp('2024-01-15 14:30:00')

Timezone-aware:
- Has timezone info (tz attribute is not None)
- Represents a specific moment in time
- Can be converted between timezones
- Example: pd.Timestamp('2024-01-15 14:30:00', tz='UTC')

Why other answers are wrong:
- A) DST handling is a feature, not the definition of aware
- C) Aware datetimes can be in ANY timezone, not just UTC
- D) pd.to_datetime() can create either naive or aware

Important rules:
- Don't mix naive and aware in comparisons (TypeError)
- Use tz_localize() to make naive -> aware
- Use tz_convert() to change between timezones
- Use tz_localize(None) to make aware -> naive

COMMON GOTCHA: Mixing naive and aware datetimes causes errors!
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
naive = pd.Timestamp('2024-01-15 14:30:00')
aware_utc = pd.Timestamp('2024-01-15 14:30:00', tz='UTC')
aware_ny = aware_utc.tz_convert('America/New_York')

print(f"Naive:     {naive}")
print(f"           tz = {naive.tz}")
print()
print(f"Aware UTC: {aware_utc}")
print(f"           tz = {aware_utc.tz}")
print()
print(f"Aware NY:  {aware_ny}")
print(f"           tz = {aware_ny.tz}")
