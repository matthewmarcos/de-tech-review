"""
Question: matplotlib - Multiple Lines
Difficulty: Easy
Time: 2 minutes
"""

import matplotlib.pyplot as plt
import numpy as np

print("="*70)
print("QUESTION: Plotting Multiple Lines on Same Axes")
print("="*70)
print()
print("How do you plot multiple lines on the SAME axes?")
print()
print("Options:")
print("  A) Call plt.plot() multiple times before plt.show()")
print("  B) Pass all data to a single plt.plot() call as nested lists")
print("  C) Use plt.multiplot()")
print("  D) Both A and B are valid approaches")
print()

# Sample data
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

print("Sample data:")
print(f"x: 0 to 10 (100 points)")
print(f"y1: sin(x)")
print(f"y2: cos(x)")
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "D"
EXPLANATION = """
The correct answer is D: Both A and B are valid approaches

Method 1 - Multiple plt.plot() calls:
  plt.plot(x, y1)
  plt.plot(x, y2)
  plt.show()

Method 2 - Single plt.plot() call:
  plt.plot(x, y1, x, y2)
  # Format: x1, y1, x2, y2, x3, y3, ...

Method 3 - Plot DataFrame (as seen in q01):
  plt.plot(df)  # Each column becomes a line

All methods add lines to the SAME axes until you:
- Call plt.show()
- Create a new figure with plt.figure()

Why other answers are wrong:
- A) and B) are both correct, so C must be wrong
- C) No function called plt.multiplot() exists

COMMON GOTCHA: Creating multiple figures instead of adding to same axes!
Each plt.figure() creates a new window.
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

# Method 1: Multiple calls
plt.subplot(1, 2, 1)
plt.plot(x, y1, label='sin(x)')
plt.plot(x, y2, label='cos(x)')
plt.legend()
plt.title('Method 1: Multiple plt.plot() calls')

# Method 2: Single call
plt.subplot(1, 2, 2)
plt.plot(x, y1, x, y2)
plt.title('Method 2: Single plt.plot(x, y1, x, y2)')

plt.tight_layout()
plt.show()
