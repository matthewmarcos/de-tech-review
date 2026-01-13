"""
Question: matplotlib - Bar Charts
Difficulty: Easy
Time: 2 minutes
"""

import matplotlib.pyplot as plt

print("="*70)
print("QUESTION: Vertical vs Horizontal Bar Chart")
print("="*70)
print()
print("What is the function for creating a VERTICAL bar chart?")
print()
print("Options:")
print("  A) plt.bar()")
print("  B) plt.barh()")
print("  C) plt.vbar()")
print("  D) plt.bar(orientation='vertical')")
print()

# Sample data
categories = ['A', 'B', 'C', 'D']
values = [25, 40, 30, 55]

print("Sample data:")
print(f"categories = {categories}")
print(f"values = {values}")
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "A"
EXPLANATION = """
The correct answer is A: plt.bar()

Bar chart functions:
- plt.bar()  : VERTICAL bars (categories on x-axis, values on y-axis)
- plt.barh() : HORIZONTAL bars (categories on y-axis, values on x-axis)

The 'h' in barh stands for 'horizontal'.

Why other answers are wrong:
- B) barh() creates HORIZONTAL bars, not vertical
- C) No function called vbar() exists
- D) bar() doesn't have an 'orientation' parameter

Key parameters for bar():
- width: Width of bars (default 0.8)
- color: Bar color
- edgecolor: Bar edge color
- bottom: Base value for stacked bars

COMMON GOTCHA: Confusing bar() and barh()!
- bar = vertical (default, most common)
- barh = horizontal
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
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.bar(categories, values)
plt.title('plt.bar() - Vertical')

plt.subplot(1, 2, 2)
plt.barh(categories, values)
plt.title('plt.barh() - Horizontal')

plt.tight_layout()
plt.show()
