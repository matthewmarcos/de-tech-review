"""
matplotlib - Labels and Legends

Difficulty: Easy | Time: 2 minutes

To add labels to the x and y axes:
    plt.xlabel('X')
    plt.ylabel('Y')

Common labeling functions:
- plt.xlabel('text')  : X-axis label
- plt.ylabel('text')  : Y-axis label
- plt.title('text')   : Plot title
- plt.legend()        : Show legend (needs label= in plot calls)

For subplots (object-oriented style):
- ax.set_xlabel('text')
- ax.set_ylabel('text')
- ax.set_title('text')
- ax.legend()

Adding legends:
    plt.plot(x, y, label='My Line')  # Specify label in plot
    plt.legend()                      # Display legend

    # Or specify labels in legend():
    plt.legend(['Line 1', 'Line 2'])

Why these don't work:
- plt.label() doesn't exist
- plt.axis_labels() doesn't exist
- plt.set_labels() doesn't exist (set_* is for Axes objects)

Common gotcha: Mixing up pyplot functions with Axes methods!
"""

import matplotlib.pyplot as plt
import numpy as np

# Sample data
x = np.linspace(0, 10, 100)
y = np.sin(x)

print("Sample data: sin wave")

# Create plot with labels and legend
plt.figure(figsize=(8, 6))
plt.plot(x, y, label='sin(x)')
plt.xlabel('X Axis Label')
plt.ylabel('Y Axis Label')
plt.title('Plot Title')
plt.legend()
plt.show()
