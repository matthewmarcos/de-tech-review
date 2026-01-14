"""
matplotlib - Bar Charts (Vertical vs Horizontal)

Difficulty: Easy | Time: 2 minutes

Bar chart functions:
- plt.bar()  : VERTICAL bars (categories on x-axis, values on y-axis)
- plt.barh() : HORIZONTAL bars (categories on y-axis, values on x-axis)

The 'h' in barh stands for 'horizontal'.

Key parameters for bar():
- width: Width of bars (default 0.8)
- color: Bar color
- edgecolor: Bar edge color
- bottom: Base value for stacked bars

Why other approaches fail:
- vbar() doesn't exist
- bar() doesn't have an 'orientation' parameter

Common gotcha: Confusing bar() and barh()!
- bar = vertical (default, most common)
- barh = horizontal
"""

import matplotlib.pyplot as plt

# Sample data
categories = ['A', 'B', 'C', 'D']
values = [25, 40, 30, 55]

print("Sample data:")
print(f"categories = {categories}")
print(f"values = {values}")

# Create vertical and horizontal bar charts
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.bar(categories, values)
plt.title('plt.bar() - Vertical')

plt.subplot(1, 2, 2)
plt.barh(categories, values)
plt.title('plt.barh() - Horizontal')

plt.tight_layout()
plt.show()
