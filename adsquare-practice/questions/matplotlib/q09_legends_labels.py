"""
Question: matplotlib - Labels and Legends
Difficulty: Easy
Time: 2 minutes
"""

import matplotlib.pyplot as plt
import numpy as np

print("="*70)
print("QUESTION: Adding Axis Labels")
print("="*70)
print()
print("How do you add labels to the x and y axes?")
print()
print("Options:")
print("  A) plt.xlabel('X'), plt.ylabel('Y')")
print("  B) plt.label(x='X', y='Y')")
print("  C) plt.axis_labels('X', 'Y')")
print("  D) plt.set_labels(xlabel='X', ylabel='Y')")
print()

# Sample data
x = np.linspace(0, 10, 100)
y = np.sin(x)

print("Sample data: sin wave")
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "A"
EXPLANATION = """
The correct answer is A: plt.xlabel('X'), plt.ylabel('Y')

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

Why other answers are wrong:
- B) No plt.label() function exists
- C) No plt.axis_labels() function exists
- D) No plt.set_labels() function exists (set_* is for Axes objects)

COMMON GOTCHA: Mixing up pyplot functions with Axes methods!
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
print("Demonstration (close the plot window to continue):")
plt.figure(figsize=(8, 6))
plt.plot(x, y, label='sin(x)')
plt.xlabel('X Axis Label')
plt.ylabel('Y Axis Label')
plt.title('Plot Title')
plt.legend()
plt.show()
