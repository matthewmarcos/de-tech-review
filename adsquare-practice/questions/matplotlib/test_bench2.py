import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.axes import Axes
from matplotlib.container import BarContainer
from matplotlib.figure import Figure
from numpy.typing import NDArray

# Sample data
np.random.seed(42)
df: pd.DataFrame = pd.DataFrame({
    'names': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
    'age': np.random.randint(6, 77, 5)
})


print(df.head())


fig: Figure
ax1: Axes
ax2: Axes
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 10))

n: NDArray[np.floating[np.Any]]
bins: NDArray[np.floating[np.Any]]
patches: BarContainer
n, bins, patches = ax1.hist(df['age'], bins=4)
ax1.set_title('Ages histogramPlot')

print('n: ', n)
print('bins: ', bins)
print('patches: ', patches)

# Create bin range labels and position them at bin centers
bin_labels: list[str] = [f'{bins[i]:.0f}-{bins[i+1]:.0f}' for i in range(len(bins)-1)]
bin_centers: list[float] = [(bins[i] + bins[i+1]) / 2 for i in range(len(bins)-1)]
ax1.set_xticks(bin_centers)
ax1.set_xticklabels(bin_labels, rotation=-90, ha='center')


df.sort_values('age', ascending=False, inplace=True)
ax2.barh(df['names'], df['age'])
ax2.set_title('Ages bar plot')

plt.tight_layout()
plt.show()