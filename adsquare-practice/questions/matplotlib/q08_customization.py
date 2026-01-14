"""
matplotlib - Line Color Customization

Difficulty: Easy | Time: 2 minutes

Multiple ways to specify line color (all valid):

1. color='red' or color='r' (full parameter)
2. c='red' or c='r' (shorthand for color)
3. 'r' as format string (combined with line/marker style)

Color specification options:
- Named colors: 'red', 'blue', 'green', 'cyan', 'magenta', 'yellow', 'black', 'white'
- Short codes: 'r', 'b', 'g', 'c', 'm', 'y', 'k', 'w'
- Hex codes: '#FF0000', '#00FF00'
- RGB tuples: (1.0, 0.0, 0.0)
- RGBA tuples: (1.0, 0.0, 0.0, 0.5) for transparency

Format strings combine color + line + marker:
- 'r-'   : Red solid line
- 'b--'  : Blue dashed line
- 'go'   : Green circles (no line)
- 'k^-'  : Black triangles with solid line

Common gotcha: Thinking there's only one way to specify colors!
"""

import matplotlib.pyplot as plt
import numpy as np

# Sample data
x = np.linspace(0, 10, 100)
y = np.sin(x)

print("Sample data: sin wave")

# Demonstrate different ways to set color to red
plt.figure(figsize=(12, 3))

plt.subplot(1, 4, 1)
plt.plot(x, y, color='red')
plt.title("color='red'")

plt.subplot(1, 4, 2)
plt.plot(x, y, c='red')
plt.title("c='red'")

plt.subplot(1, 4, 3)
plt.plot(x, y, 'r')
plt.title("'r' format string")

plt.subplot(1, 4, 4)
plt.plot(x, y, color='#FF0000')
plt.title("color='#FF0000'")

plt.tight_layout()
plt.show()
