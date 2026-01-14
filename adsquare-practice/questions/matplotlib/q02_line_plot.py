"""
matplotlib - Line Plot with Markers

Difficulty: Easy | Time: 2 minutes

To create a line plot with circular markers at each data point:
    plt.plot(x, y, marker='o')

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

Why other approaches fail:
- marker='circle' is not valid; use 'o' shorthand
- 'points' is not a valid parameter
- add_markers() method doesn't exist

Common gotcha: Using full word 'circle' instead of shorthand 'o'!
"""

import matplotlib.pyplot as plt

# Sample data
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

print("Sample data:")
print(f"x = {x}")
print(f"y = {y}")

# Create line plots with markers
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.plot(x, y, marker='o')
plt.title("marker='o'")

plt.subplot(1, 2, 2)
plt.plot(x, y, 'o-', markersize=10)
plt.title("'o-' format string")

plt.tight_layout()
plt.show()
