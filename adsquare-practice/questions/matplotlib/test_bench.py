from pandas import DataFrame as df
import matplotlib.pyplot as plt
import numpy as np

# Sample data
df = df({
    'x': [1, 2, 3, 4, 5],
    'y': [1, 2, 3, 4, 5][::-1]
})
np.random.seed(42)
x = np.random.randn(20)
y = np.random.randn(20)

print(df.head())


fig, (ax1,ax2,ax3,ax4) = plt.subplots(1, 4, figsize=(10, 10))
ax1.plot(df, marker='s') # Square
ax1.set_title('Test Line Plot')
ax1.set_xlabel('X Label')
ax1.set_ylabel('Y Label')
ax1.legend(['Line 1', 'Line 2'])


ax2.bar(['X', 'Y'] [5, 10], marker='s')
ax2.set_title('Test Bar Plot')
ax2.set_xlabel('X Label')
ax2.set_ylabel('Y Label')
ax2.legend(['Cat X', 'Cat Y'])

ax3.barh(['X', 'Y'] [5, 10], marker='s')
ax3.set_title('Test Bar Plot')
ax3.set_xlabel('X Label')
ax3.set_ylabel('Y Label')
ax3.legend(['Cat X', 'Cat Y'])

ax4.scatter(x, y)

plt.show()