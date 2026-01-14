"""
matplotlib - Histogram with Custom Bins

Difficulty: Easy | Time: 2 minutes

To create a histogram with exactly 20 bins:
    plt.hist(data, bins=20)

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

Why other approaches fail:
- 'nbins' is not a valid parameter
- Function is hist(), not histogram()
- 'range' specifies min/max values, not number of bins

Common gotcha: Confusing 'bins' (number of bins) with 'range' (data limits)!
"""

import matplotlib.pyplot as plt
import numpy as np

# Sample data
np.random.seed(42)
data = np.random.randn(1000)

print("Sample data: 1000 random values from normal distribution")
print(f"Min: {data.min():.2f}, Max: {data.max():.2f}")

# Create histograms with different bin counts
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.hist(data, bins=10)
plt.title('bins=10')

plt.subplot(1, 2, 2)
plt.hist(data, bins=20)
plt.title('bins=20')

plt.tight_layout()
plt.show()
