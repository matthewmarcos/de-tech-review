"""
matplotlib - Plotting Multiple Lines on Same Axes

Difficulty: Easy | Time: 2 minutes

There are multiple valid ways to plot multiple lines on the same axes:

Method 1 - Multiple plt.plot() calls:
    plt.plot(x, y1)
    plt.plot(x, y2)
    plt.show()

Method 2 - Single plt.plot() call:
    plt.plot(x, y1, x, y2)
    # Format: x1, y1, x2, y2, x3, y3, ...

Method 3 - Plot DataFrame:
    plt.plot(df)  # Each column becomes a line

All methods add lines to the SAME axes until you:
- Call plt.show()
- Create a new figure with plt.figure()

Note: plt.multiplot() does not exist.

Common gotcha: Creating multiple figures instead of adding to same axes!
Each plt.figure() creates a new window.
"""

import matplotlib.pyplot as plt
import numpy as np

# Sample data
x = np.linspace(0, 10, 100)
x2 = np.linspace(3, 10, 100)    # 3 to 10, 100 points
y1 = np.sin(x)
y2 = np.cos(x)

print("Sample data:")
print("x: 0 to 10 (100 points)")
print("y1: sin(x)")
print("y2: cos(x)")

plt.figure(figsize=(10, 4))

# Method 1: Multiple calls
plt.subplot(1, 2, 1)
plt.plot(x, y1, label='sin(x)')
plt.plot(x, y2, label='cos(x)')
plt.legend()
plt.title('Method 1: Multiple plt.plot() calls')

# Method 2: Single call
plt.subplot(1, 2, 2)
plt.plot(x, y1, x2, y2)
plt.title('Method 2: Single plt.plot(x, y1, x, y2)')

plt.tight_layout()
plt.show()
