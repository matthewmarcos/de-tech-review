"""
Question: datetime - Timestamp Formats (CRITICAL - from Glassdoor review)
Difficulty: Medium
Time: 2 minutes
"""

import pandas as pd

print("="*70)
print("QUESTION: Valid Timestamp Formats [CRITICAL]")
print("="*70)
print()
print("Which timestamp format is ISO 8601 compliant and WELL-DEFINED?")
print()
print("Options:")
print("  A) '2024-01-15'")
print("  B) '01/15/2024'")
print("  C) '2024-01-15T14:30:00Z'")
print("  D) '15-Jan-2024 2:30 PM'")
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "C"
EXPLANATION = """
The correct answer is C: '2024-01-15T14:30:00Z'

Why C is correct (ISO 8601 format):
- Date: YYYY-MM-DD (2024-01-15)
- Time separator: 'T'
- Time: HH:MM:SS (14:30:00)
- Timezone: 'Z' means UTC (Zulu time)

This format is:
- Unambiguous internationally
- Sortable as strings
- Machine-readable
- Self-describing

Why other formats are problematic:
- A) '2024-01-15' - Missing time component; could be start/end of day
- B) '01/15/2024' - Ambiguous! Could be Jan 15 or 15th of month 1 (varies by locale)
- D) '15-Jan-2024 2:30 PM' - Non-standard, locale-dependent, missing timezone

ISO 8601 variations:
- 2024-01-15T14:30:00Z       (UTC)
- 2024-01-15T14:30:00+01:00  (With timezone offset)
- 2024-01-15T14:30:00.123Z   (With milliseconds)

COMMON GOTCHA: Thinking any parseable date is "well-defined" -
timezone and unambiguous format matter!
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
print("Parsing different formats:")
formats = [
    '2024-01-15',
    '01/15/2024',
    '2024-01-15T14:30:00Z',
    '15-Jan-2024 2:30 PM'
]
for fmt in formats:
    try:
        parsed = pd.to_datetime(fmt)
        print(f"  '{fmt}' -> {parsed} (tz: {parsed.tz})")
    except Exception as e:
        print(f"  '{fmt}' -> Error: {e}")
