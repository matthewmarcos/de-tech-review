"""
matplotlib - Scatter Plot Point Size

Difficulty: Easy | Time: 2 minutes

For plt.scatter(), the parameter that controls point size is: s=

Key parameters for plt.scatter():
- s: Size of markers (can be scalar or array)
- c: Color of markers (can be scalar or array for colormap)
- marker: Marker style ('o', 's', '^', etc.)
- alpha: Transparency (0-1)
- cmap: Colormap when c is an array

Note the difference from plt.plot():
- plt.scatter(): Uses 's' for size
- plt.plot(): Uses 'markersize' or 'ms' for size

Why other approaches fail:
- 'size' is not a valid parameter
- 'pointsize' is not a valid parameter
- 'markersize' is for plt.plot(), not plt.scatter()

Common gotcha: Using 'size' or 'markersize' instead of 's'!
The 's' is in units of points^2, so s=100 gives markers roughly 10 points across.
"""

import matplotlib.pyplot as plt
import numpy as np

# Sample data
np.random.seed(42)
x = np.random.randn(20)
y = np.random.randn(20)

print("Sample data (random points):")
print(f"x: {x} (20 points)")
print(f"y: {y} (20 points)")

# Create scatter plots with different sizes
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.scatter(x, y, s=50, marker='s')
plt.title('s=50 (default-ish)')

plt.subplot(1, 2, 2)
plt.scatter(x, y, s=200)
plt.title('s=200 (larger)')

plt.tight_layout()
plt.show()
