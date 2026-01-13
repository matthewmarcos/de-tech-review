"""
Question: datetime - ISO 8601 Formats
Difficulty: Easy
Time: 2 minutes
"""

import pandas as pd

print("="*70)
print("QUESTION: Valid ISO 8601 Formats")
print("="*70)
print()
print("Which of the following is a VALID ISO 8601 timestamp format?")
print()
print("Options:")
print("  A) 2024/01/15 14:30:00")
print("  B) 2024-01-15T14:30:00+00:00")
print("  C) January 15, 2024 2:30 PM")
print("  D) 15-01-2024T14:30:00")
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: 2024-01-15T14:30:00+00:00

ISO 8601 format requirements:
- Date: YYYY-MM-DD (year-month-day)
- Separator between date and time: 'T'
- Time: HH:MM:SS (24-hour format)
- Timezone: 'Z' (UTC) or '+HH:MM' / '-HH:MM' offset

Valid ISO 8601 examples:
- 2024-01-15                    (date only)
- 2024-01-15T14:30:00           (naive datetime)
- 2024-01-15T14:30:00Z          (UTC)
- 2024-01-15T14:30:00+00:00     (UTC with offset)
- 2024-01-15T14:30:00+05:30     (India timezone)
- 2024-01-15T14:30:00.123Z      (with milliseconds)
- 2024-01-15T14:30:00.123456Z   (with microseconds)

Why other options are wrong:
- A) Uses '/' separator instead of '-'; uses space instead of 'T'
- C) Human-readable format, not ISO 8601
- D) Wrong date order (DD-MM-YYYY instead of YYYY-MM-DD)

COMMON GOTCHA: Date order! ISO 8601 is always YEAR first (big-endian).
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
formats = [
    ('2024/01/15 14:30:00', 'Not ISO (wrong separators)'),
    ('2024-01-15T14:30:00+00:00', 'Valid ISO 8601'),
    ('January 15, 2024 2:30 PM', 'Not ISO (human readable)'),
    ('15-01-2024T14:30:00', 'Not ISO (wrong date order)')
]

for fmt, description in formats:
    try:
        parsed = pd.to_datetime(fmt)
        print(f"  '{fmt}'")
        print(f"    -> {parsed}")
        print(f"    Status: {description}")
    except:
        print(f"  '{fmt}'")
        print(f"    -> Parse error")
        print(f"    Status: {description}")
    print()
