"""
Question: matplotlib - Line Plot with Markers
Difficulty: Easy
Time: 2 minutes
"""

import matplotlib.pyplot as plt
import numpy as np

print("="*70)
print("QUESTION: Line Plot with Circular Markers")
print("="*70)
print()
print("How do you create a line plot with circular markers at each data point?")
print()
print("Options:")
print("  A) plt.plot(x, y, marker='circle')")
print("  B) plt.plot(x, y, marker='o')")
print("  C) plt.plot(x, y, points='o')")
print("  D) plt.plot(x, y).add_markers('o')")
print()

# Sample data
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

print("Sample data:")
print(f"x = {x}")
print(f"y = {y}")
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: plt.plot(x, y, marker='o')

Common marker styles:
- 'o'  : Circle
- 's'  : Square
- '^'  : Triangle up
- 'v'  : Triangle down
- 'd'  : Diamond
- '+'  : Plus
- 'x'  : X
- '*'  : Star
- '.'  : Point

You can also combine line style and marker in a format string:
- plt.plot(x, y, 'o-')   : Circle markers with solid line
- plt.plot(x, y, 's--')  : Square markers with dashed line
- plt.plot(x, y, '^:')   : Triangle markers with dotted line

Why other answers are wrong:
- A) 'circle' is not a valid marker code; use 'o'
- C) 'points' is not a valid parameter
- D) No add_markers() method exists

COMMON GOTCHA: Using full word 'circle' instead of shorthand 'o'!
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
print("Demonstration (close the plot window to continue):")
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.plot(x, y, marker='o')
plt.title("marker='o'")

plt.subplot(1, 2, 2)
plt.plot(x, y, 'o-', markersize=10)
plt.title("'o-' format string")

plt.tight_layout()
plt.show()
