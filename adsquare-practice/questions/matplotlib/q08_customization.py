"""
Question: matplotlib - Line Customization
Difficulty: Easy
Time: 2 minutes
"""

import matplotlib.pyplot as plt
import numpy as np

print("="*70)
print("QUESTION: Changing Line Color")
print("="*70)
print()
print("How do you change the line color to red?")
print()
print("Options:")
print("  A) plt.plot(x, y, color='red')")
print("  B) plt.plot(x, y, c='red')")
print("  C) plt.plot(x, y, 'r')")
print("  D) All of the above work")
print()

# Sample data
x = np.linspace(0, 10, 100)
y = np.sin(x)

print("Sample data: sin wave")
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "D"
EXPLANATION = """
The correct answer is D: All of the above work

Ways to specify color:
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

COMMON GOTCHA: Thinking there's only one way to specify colors!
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
