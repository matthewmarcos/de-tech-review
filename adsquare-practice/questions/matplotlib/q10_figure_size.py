"""
Question: matplotlib - Figure Size
Difficulty: Easy
Time: 2 minutes
"""

import matplotlib.pyplot as plt
import numpy as np

print("="*70)
print("QUESTION: Setting Figure Size")
print("="*70)
print()
print("How do you set the figure size to 10 inches wide by 6 inches tall?")
print()
print("Options:")
print("  A) plt.figure(figsize=(10, 6))")
print("  B) plt.figure(size=(10, 6))")
print("  C) plt.figure(width=10, height=6)")
print("  D) plt.figsize(10, 6)")
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "A"
EXPLANATION = """
The correct answer is A: plt.figure(figsize=(10, 6))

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

Why other answers are wrong:
- B) 'size' is not a valid parameter; use 'figsize'
- C) No separate width/height parameters; use tuple
- D) No plt.figsize() function exists

COMMON GOTCHA:
1. Using 'size' instead of 'figsize'
2. Getting width/height order wrong (it's width FIRST)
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
print("Demonstration (close the plot windows to continue):")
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
