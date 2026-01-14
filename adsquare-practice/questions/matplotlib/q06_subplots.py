"""
matplotlib - Creating Subplot Grids

Difficulty: Medium | Time: 2 minutes

To create a 2x2 grid of subplots:
    fig, axes = plt.subplots(2, 2)

Key distinction:
- plt.subplots(rows, cols): Creates figure AND all axes at once
- plt.subplot(rows, cols, index): Selects ONE subplot from grid

plt.subplots() returns:
- fig: The Figure object
- axes: Array of Axes objects (2x2 array for 2x2 grid)

Usage:
    fig, axes = plt.subplots(2, 2)
    axes[0, 0].plot(x, y)  # Top-left
    axes[0, 1].plot(x, y)  # Top-right
    axes[1, 0].plot(x, y)  # Bottom-left
    axes[1, 1].plot(x, y)  # Bottom-right

Alternative with plt.subplot():
    plt.subplot(2, 2, 1)  # Activate top-left
    plt.plot(x, y)
    plt.subplot(2, 2, 2)  # Activate top-right
    plt.plot(x, y)

Why other approaches fail:
- subplot(2, 2) is missing the index (which subplot to activate)
- grid() is for showing gridlines, not creating subplot grids
- figure() doesn't have a subplots parameter

Common gotcha: Confusing subplots() (creates all at once) with subplot() (selects one)!
"""

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)

# Create a 2x2 grid of subplots
fig, axes = plt.subplots(2, 2, figsize=(10, 8))

axes[0, 0].plot(x, np.sin(x))
axes[0, 0].set_title('Top-left: sin(x)')

axes[0, 1].plot(x, np.cos(x))
axes[0, 1].set_title('Top-right: cos(x)')

axes[1, 0].plot(x, np.tan(x))
axes[1, 0].set_ylim(-5, 5)
axes[1, 0].set_title('Bottom-left: tan(x)')

axes[1, 1].plot(x, x**2)
axes[1, 1].set_title('Bottom-right: x²')

plt.tight_layout()
plt.show()
