"""
Question: matplotlib - Scatter Plot
Difficulty: Easy
Time: 2 minutes
"""

import matplotlib.pyplot as plt
import numpy as np

print("="*70)
print("QUESTION: Scatter Plot Point Size")
print("="*70)
print()
print("What parameter controls the SIZE of points in a scatter plot?")
print()
print("Options:")
print("  A) size=")
print("  B) s=")
print("  C) pointsize=")
print("  D) markersize=")
print()

# Sample data
np.random.seed(42)
x = np.random.randn(20)
y = np.random.randn(20)

print("Sample data (random points):")
print(f"x: {x[:5]}... (20 points)")
print(f"y: {y[:5]}... (20 points)")
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: s=

For plt.scatter(), key parameters are:
- s: Size of markers (can be scalar or array)
- c: Color of markers (can be scalar or array for colormap)
- marker: Marker style ('o', 's', '^', etc.)
- alpha: Transparency (0-1)
- cmap: Colormap when c is an array

Note the difference from plt.plot():
- plt.scatter(): Uses 's' for size
- plt.plot(): Uses 'markersize' or 'ms' for size

Why other answers are wrong:
- A) 'size' is not a valid parameter
- C) 'pointsize' is not a valid parameter
- D) 'markersize' is for plt.plot(), not plt.scatter()

COMMON GOTCHA: Using 'size' or 'markersize' instead of 's'!
The 's' is in units of points^2, so s=100 gives markers roughly 10 points across.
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
plt.scatter(x, y, s=50)
plt.title('s=50 (default-ish)')

plt.subplot(1, 2, 2)
plt.scatter(x, y, s=200)
plt.title('s=200 (larger)')

plt.tight_layout()
plt.show()
