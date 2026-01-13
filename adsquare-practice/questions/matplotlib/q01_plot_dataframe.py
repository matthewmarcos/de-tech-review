"""
Question: matplotlib - Plotting DataFrames (CRITICAL - from Glassdoor review)
Difficulty: Medium
Time: 2 minutes
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

print("="*70)
print("QUESTION: plt.plot(df) Behavior [CRITICAL]")
print("="*70)
print()
print("Given a pandas DataFrame 'df' with five float columns, what does")
print("pyplot.plot(df) produce?")
print()
print("Options:")
print("  A) An error because plot() doesn't accept DataFrames")
print("  B) A single line using the first column as x and others as y")
print("  C) Five separate lines, one per column, with index as x-axis")
print("  D) A bar chart with five bars")
print()

# Create sample DataFrame with 5 float columns
df = pd.DataFrame({
    'col1': np.random.randn(10).cumsum(),
    'col2': np.random.randn(10).cumsum(),
    'col3': np.random.randn(10).cumsum(),
    'col4': np.random.randn(10).cumsum(),
    'col5': np.random.randn(10).cumsum()
})

print("DataFrame preview:")
print(df.head())
print()
print(f"Shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "C"
EXPLANATION = """
The correct answer is C: Five separate lines, one per column, with index as x-axis

What plt.plot(df) does:
1. Treats the DataFrame INDEX as the x-axis values
2. Plots EACH COLUMN as a separate line
3. Automatically assigns different colors to each line
4. Creates legend entries for each column name

This is a very common operation for visualizing multiple time series
or comparing trends across different variables.

Why other answers are wrong:
- A) matplotlib DOES accept DataFrames directly since matplotlib 1.5+
- B) It doesn't use first column as x; it uses the INDEX as x
- D) plot() creates line plots by default, not bar charts

Key points:
- Each column becomes a separate line
- Index becomes x-axis
- Automatic color cycling
- Column names become legend labels (if legend is shown)

COMMON GOTCHA: Expecting an error or not knowing that each column becomes a line!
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
plt.figure(figsize=(10, 6))
plt.plot(df)
plt.title('plt.plot(df) - Each column is a separate line')
plt.xlabel('Index')
plt.ylabel('Value')
plt.legend(df.columns)
plt.show()
