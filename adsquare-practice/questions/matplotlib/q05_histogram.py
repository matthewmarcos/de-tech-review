"""
Question: matplotlib - Histogram
Difficulty: Easy
Time: 2 minutes
"""

import matplotlib.pyplot as plt
import numpy as np

print("="*70)
print("QUESTION: Histogram with Custom Bins")
print("="*70)
print()
print("How do you create a histogram with exactly 20 bins?")
print()
print("Options:")
print("  A) plt.hist(data, bins=20)")
print("  B) plt.hist(data, nbins=20)")
print("  C) plt.histogram(data, 20)")
print("  D) plt.hist(data, range=20)")
print()

# Sample data
np.random.seed(42)
data = np.random.randn(1000)

print("Sample data: 1000 random values from normal distribution")
print(f"Min: {data.min():.2f}, Max: {data.max():.2f}")
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "A"
EXPLANATION = """
The correct answer is A: plt.hist(data, bins=20)

Key parameters for plt.hist():
- bins: Number of bins OR bin edges array
- range: (min, max) tuple to limit data range
- density: If True, normalize to form probability density
- cumulative: If True, show cumulative histogram
- histtype: 'bar', 'step', 'stepfilled', etc.

bins parameter options:
- Integer: Number of equal-width bins
- Sequence: Specific bin edges
- String: 'auto', 'fd', 'sturges', etc. for automatic

Why other answers are wrong:
- B) 'nbins' is not a valid parameter
- C) Function is hist(), not histogram()
- D) 'range' specifies min/max values, not number of bins

COMMON GOTCHA: Confusing 'bins' (number of bins) with 'range' (data limits)!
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
plt.hist(data, bins=10)
plt.title('bins=10')

plt.subplot(1, 2, 2)
plt.hist(data, bins=20)
plt.title('bins=20')

plt.tight_layout()
plt.show()
