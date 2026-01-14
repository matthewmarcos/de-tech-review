"""
matplotlib - Plotting DataFrames (CRITICAL)

Difficulty: Medium | Time: 2 minutes

What plt.plot(df) does with a DataFrame with 5 float columns:
1. Treats the DataFrame INDEX as the x-axis values
2. Plots EACH COLUMN as a separate line
3. Automatically assigns different colors to each line
4. Creates legend entries for each column name

This is a very common operation for visualizing multiple time series
or comparing trends across different variables.

Key points:
- Each column becomes a separate line
- Index becomes x-axis
- Automatic color cycling
- Column names become legend labels (if legend is shown)

Common misconceptions:
- matplotlib DOES accept DataFrames directly (since matplotlib 1.5+)
- It doesn't use first column as x; it uses the INDEX as x
- plot() creates line plots by default, not bar charts

Common gotcha: Expecting an error or not knowing that each column becomes a line!
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Create sample DataFrame with 5 float columns
np.random.seed(42)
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

# Plot the DataFrame - each column becomes a line
plt.figure(figsize=(10, 6))
plt.plot(df)
plt.title('plt.plot(df) - Each column is a separate line')
plt.xlabel('Index')
plt.ylabel('Value')
plt.legend(df.columns)
plt.show()
