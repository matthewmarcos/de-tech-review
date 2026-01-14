"""
matplotlib - Setting Figure Size

Difficulty: Easy | Time: 2 minutes

To set figure size to 10 inches wide by 6 inches tall:
    plt.figure(figsize=(10, 6))

figsize parameter:
- Takes a tuple: (width, height)
- Units are in INCHES
- Order is (width, height), not (height, width)!

Ways to set figure size:
1. plt.figure(figsize=(10, 6))
2. fig, ax = plt.subplots(figsize=(10, 6))
3. fig = plt.gcf(); fig.set_size_inches(10, 6)

Other useful figure parameters:
- dpi: Dots per inch (resolution)
- facecolor: Background color
- edgecolor: Border color

Why these don't work:
- 'size' is not a valid parameter; use 'figsize'
- No separate width/height parameters; use tuple
- plt.figsize() function doesn't exist

Common gotchas:
1. Using 'size' instead of 'figsize'
2. Getting width/height order wrong (it's width FIRST)
"""

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)
y = np.sin(x)

# Small figure
plt.figure(figsize=(5, 3))
plt.plot(x, y)
plt.title('figsize=(5, 3) - Small')
plt.tight_layout()
plt.show()

# Large figure
plt.figure(figsize=(10, 6))
plt.plot(x, y)
plt.title('figsize=(10, 6) - Large')
plt.tight_layout()
plt.show()
