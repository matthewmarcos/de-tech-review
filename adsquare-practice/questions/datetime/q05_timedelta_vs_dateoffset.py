"""
Question: datetime - Timedelta vs DateOffset
Difficulty: Medium
Time: 2 minutes
"""

import pandas as pd

print("="*70)
print("QUESTION: Timedelta vs DateOffset")
print("="*70)
print()
print("What is the difference between pd.Timedelta and pd.DateOffset?")
print()
print("Options:")
print("  A) Timedelta is for hours/minutes; DateOffset is for days/months")
print("  B) Timedelta is fixed duration; DateOffset is calendar-aware")
print("  C) Timedelta is deprecated; use DateOffset instead")
print("  D) They are interchangeable for all date arithmetic")
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: Timedelta is fixed duration; DateOffset is calendar-aware

pd.Timedelta:
- Fixed, absolute duration
- Always same length regardless of calendar
- Good for: hours, minutes, seconds, days (fixed 24h)
- Example: pd.Timedelta(days=30) is ALWAYS 30 days

pd.DateOffset:
- Calendar-aware, relative duration
- Respects calendar rules (month lengths, leap years)
- Good for: months, years, business days
- Example: pd.DateOffset(months=1) varies (28-31 days)

Key example - adding 1 month:
  Jan 31 + Timedelta(days=30) = Mar 2 (wrong month!)
  Jan 31 + DateOffset(months=1) = Feb 28/29 (correct!)

Why other answers are wrong:
- A) Both can handle any time unit; difference is calendar awareness
- C) Timedelta is NOT deprecated
- D) They behave differently for month/year operations

COMMON GOTCHA: Using Timedelta(days=30) for "1 month" operations!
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
date = pd.Timestamp('2024-01-31')
print(f"Start date: {date}")
print()
print("Adding 1 month:")
print(f"  + Timedelta(days=30):  {date + pd.Timedelta(days=30)}")
print(f"  + DateOffset(months=1): {date + pd.DateOffset(months=1)}")
print()
print("Notice: Timedelta gives March 1, DateOffset gives Feb 29 (leap year)")
