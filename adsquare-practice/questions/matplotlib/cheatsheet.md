# Matplotlib Cheatsheet

## 1. Key Concepts

### Figure vs Axes

| Concept | Description | Creation |
|---------|-------------|----------|
| **Figure** | The entire window/canvas | `fig = plt.figure()` |
| **Axes** | A single plot area within a figure | `ax = fig.add_subplot()` or via `plt.subplots()` |

A Figure can contain multiple Axes (subplots).

```python
# Single plot
fig, ax = plt.subplots()

# Multiple subplots (2 rows, 3 columns)
fig, axes = plt.subplots(2, 3)  # axes is a 2D array
```

### Anatomy of an Axes

```
┌─────────────────────────────────────────────────┐
│                    Title                        │
│  ┌───────────────────────────────────────────┐  │
│  │ ↑                                         │  │
│  │ │  Y-axis                    ┌─────────┐  │  │
│  │ │  label         Plot Area   │ Legend  │  │  │
│  │ │                            └─────────┘  │  │
│  │ │      (Spines form the border)           │  │
│  │ └──────────────────────────────────────→  │  │
│  │              X-axis label                 │  │
│  └───────────────────────────────────────────┘  │
│        ↑ Y-ticks              X-ticks →         │
└─────────────────────────────────────────────────┘
```

### Parts of Axes & How to Access

| Part | pyplot (stateful) | Axes object (OO style) |
|------|-------------------|------------------------|
| **Title** | `plt.title('text')` | `ax.set_title('text')` |
| **X-label** | `plt.xlabel('text')` | `ax.set_xlabel('text')` |
| **Y-label** | `plt.ylabel('text')` | `ax.set_ylabel('text')` |
| **X-limits** | `plt.xlim(min, max)` | `ax.set_xlim(min, max)` |
| **Y-limits** | `plt.ylim(min, max)` | `ax.set_ylim(min, max)` |
| **X-ticks** | `plt.xticks(values)` | `ax.set_xticks(values)` |
| **Y-ticks** | `plt.yticks(values)` | `ax.set_yticks(values)` |
| **Legend** | `plt.legend()` | `ax.legend()` |
| **Grid** | `plt.grid(True)` | `ax.grid(True)` |

### Accessing Figure & Axes

```python
# Get current figure
fig = plt.gcf()  # "get current figure"

# Get current axes
ax = plt.gca()   # "get current axes"

# Set figure size after creation
fig.set_size_inches(10, 6)

# Access specific spine
ax.spines['top'].set_visible(False)
ax.spines['right'].set_color('red')
# Spine keys: 'top', 'bottom', 'left', 'right'
```

### Two Styles: pyplot vs Object-Oriented

```python
# Style 1: pyplot (stateful) - quick plots
plt.plot(x, y)
plt.xlabel('X')
plt.title('My Plot')
plt.show()

# Style 2: Object-oriented - more control
fig, ax = plt.subplots()
ax.plot(x, y)
ax.set_xlabel('X')
ax.set_title('My Plot')
plt.show()
```

### Creating Subplots

```python
# Method 1: plt.subplots() - creates all at once
fig, axes = plt.subplots(2, 2)      # 2x2 grid, returns 2D array
axes[0, 0].plot(x, y)               # top-left
axes[1, 1].plot(x, y)               # bottom-right

# Method 2: plt.subplot() - activates one at a time
plt.subplot(2, 2, 1)                # (rows, cols, index) - 1-indexed!
plt.plot(x, y)
plt.subplot(2, 2, 4)
plt.plot(x, y)

# With shared axes
fig, axes = plt.subplots(2, 2, sharex=True, sharey=True)
```

---

## 2. Common Functions

### plt.plot() - Line Plots

```python
plt.plot(x, y, **kwargs)
```

| Parameter | Description | Example Values |
|-----------|-------------|----------------|
| `x, y` | Data arrays | `[1,2,3], [4,5,6]` |
| `color` / `c` | Line color | `'red'`, `'r'`, `'#FF0000'`, `(1,0,0)` |
| `linestyle` / `ls` | Line style | `'-'`, `'--'`, `':'`, `'-.'`, `'None'` |
| `linewidth` / `lw` | Line width | `0.5`, `1`, `2`, `3` |
| `marker` | Marker style | `'o'`, `'s'`, `'^'`, `'*'`, `'.'`, `'x'`, `'+'` |
| `markersize` / `ms` | Marker size | `5`, `10`, `15` |
| `label` | Legend label | `'sin(x)'` |
| `alpha` | Transparency | `0.0` (invisible) to `1.0` (opaque) |

**Format Strings** (shortcut for color + marker + line):
```python
plt.plot(x, y, 'ro-')   # red circles with solid line
plt.plot(x, y, 'b--')   # blue dashed line
plt.plot(x, y, 'g^')    # green triangles (no line)
```

| Code | Color |   | Code | Line Style |   | Code | Marker |
|------|-------|---|------|------------|---|------|--------|
| `r` | red | | `-` | solid | | `o` | circle |
| `g` | green | | `--` | dashed | | `s` | square |
| `b` | blue | | `:` | dotted | | `^` | triangle up |
| `c` | cyan | | `-.` | dash-dot | | `*` | star |
| `m` | magenta | | | | | `.` | point |
| `y` | yellow | | | | | `x` | x mark |
| `k` | black | | | | | `+` | plus |
| `w` | white | | | | | `D` | diamond |

**Example:**
```python
x = np.linspace(0, 10, 100)
plt.plot(x, np.sin(x), 'r-', linewidth=2, label='sin(x)')
plt.plot(x, np.cos(x), 'b--', linewidth=2, label='cos(x)')
plt.legend()
```

---

### plt.bar() / plt.barh() - Bar Charts

```python
plt.bar(x, height, **kwargs)   # Vertical bars
plt.barh(y, width, **kwargs)   # Horizontal bars
```

| Parameter | Description | Example Values |
|-----------|-------------|----------------|
| `x` / `y` | Bar positions | `['A','B','C']`, `[0, 1, 2]` |
| `height` / `width` | Bar sizes | `[10, 20, 30]` |
| `width` (bar) / `height` (barh) | Bar thickness | `0.8` (default), `0.5`, `1.0` |
| `color` | Bar color | `'blue'`, `['r','g','b']` |
| `edgecolor` | Border color | `'black'`, `'none'` |
| `linewidth` | Border width | `0`, `1`, `2` |
| `bottom` (bar) / `left` (barh) | Stack offset | `[0, 10, 20]` for stacking |
| `align` | Alignment | `'center'` (default), `'edge'` |
| `label` | Legend label | `'Category A'` |

**Example - Simple:**
```python
categories = ['A', 'B', 'C', 'D']
values = [25, 40, 30, 55]

plt.bar(categories, values, color='steelblue', edgecolor='black')
plt.xlabel('Category')
plt.ylabel('Value')
```

**Example - Grouped Bars:**
```python
x = np.arange(4)
width = 0.35

plt.bar(x - width/2, values1, width, label='Group 1')
plt.bar(x + width/2, values2, width, label='Group 2')
plt.xticks(x, ['A', 'B', 'C', 'D'])
plt.legend()
```

**Example - Stacked Bars:**
```python
plt.bar(categories, values1, label='Bottom')
plt.bar(categories, values2, bottom=values1, label='Top')
plt.legend()
```

---

### plt.hist() - Histograms

```python
plt.hist(x, bins=10, **kwargs)
```

| Parameter | Description | Example Values |
|-----------|-------------|----------------|
| `x` | Data array | `np.random.randn(1000)` |
| `bins` | Number of bins or edges | `10`, `20`, `[0,1,2,3]`, `'auto'` |
| `range` | Data range | `(0, 100)`, `(-3, 3)` |
| `density` | Normalize to probability | `True`, `False` |
| `cumulative` | Cumulative histogram | `True`, `False` |
| `histtype` | Histogram style | `'bar'`, `'step'`, `'stepfilled'` |
| `color` | Bar color | `'blue'`, `'#3498db'` |
| `edgecolor` | Border color | `'black'`, `'white'` |
| `alpha` | Transparency | `0.7`, `1.0` |
| `label` | Legend label | `'Distribution'` |

**Example - Basic:**
```python
data = np.random.randn(1000)
plt.hist(data, bins=30, color='skyblue', edgecolor='black')
plt.xlabel('Value')
plt.ylabel('Frequency')
```

**Example - Multiple Overlapping:**
```python
plt.hist(data1, bins=30, alpha=0.5, label='Dataset 1')
plt.hist(data2, bins=30, alpha=0.5, label='Dataset 2')
plt.legend()
```

**Example - Custom Bin Edges:**
```python
bin_edges = [0, 10, 20, 50, 100]  # Unequal bin widths
plt.hist(data, bins=bin_edges)
```

---

### plt.scatter() - Scatter Plots

```python
plt.scatter(x, y, **kwargs)
```

| Parameter | Description | Example Values |
|-----------|-------------|----------------|
| `x, y` | Data arrays | `[1,2,3]`, `[4,5,6]` |
| `s` | Marker size (⚠️ not `size`!) | `50`, `100`, `sizes_array` |
| `c` | Marker color | `'red'`, `values_array` (colormap) |
| `marker` | Marker style | `'o'`, `'s'`, `'^'`, `'*'` |
| `alpha` | Transparency | `0.5`, `1.0` |
| `cmap` | Colormap (when c is array) | `'viridis'`, `'coolwarm'`, `'RdYlBu'` |
| `edgecolors` | Edge color | `'black'`, `'none'`, `'face'` |
| `linewidths` | Edge width | `0.5`, `1`, `2` |
| `label` | Legend label | `'Points'` |

⚠️ **Note:** Use `s=` for size, NOT `size=` or `markersize=`!

**Example - Basic:**
```python
plt.scatter(x, y, s=50, c='blue', alpha=0.7)
```

**Example - Variable Size & Color:**
```python
sizes = np.random.rand(100) * 500     # Random sizes
colors = np.random.rand(100)          # Random colors (mapped to cmap)

plt.scatter(x, y, s=sizes, c=colors, cmap='viridis', alpha=0.6)
plt.colorbar()  # Show color scale
```

**Example - Bubble Chart:**
```python
# Size represents a third variable
plt.scatter(gdp, life_expectancy, s=population/1e6, alpha=0.5)
```

---

### Legends & Labels

**Adding Labels:**
```python
# Method 1: Label in plot call
plt.plot(x, y1, label='Line 1')
plt.plot(x, y2, label='Line 2')
plt.legend()

# Method 2: Labels in legend call
plt.plot(x, y1)
plt.plot(x, y2)
plt.legend(['Line 1', 'Line 2'])
```

**Legend Positioning:**
```python
plt.legend(loc='best')          # auto-position (default)
plt.legend(loc='upper right')   # specific corner
plt.legend(loc='center left')   # center of left edge
plt.legend(loc=(0.5, 0.5))      # exact coordinates (0-1)
```

| `loc` value | Position |
|-------------|----------|
| `'best'` | Auto (default) |
| `'upper right'` | Top-right |
| `'upper left'` | Top-left |
| `'lower right'` | Bottom-right |
| `'lower left'` | Bottom-left |
| `'center'` | Center |
| `'right'` | Center-right |
| `'upper center'` | Top-center |
| `'lower center'` | Bottom-center |

**Legend Outside Plot:**
```python
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()  # Adjust to prevent clipping
```

**Other Legend Parameters:**
```python
plt.legend(
  title='My Legend',      # Legend title
  fontsize=10,            # Font size
  frameon=True,           # Show frame
  fancybox=True,          # Rounded corners
  shadow=True,            # Drop shadow
  ncol=2                  # Number of columns
)
```

---

## Quick Reference Card

```python
import matplotlib.pyplot as plt
import numpy as np

# Data
x = np.linspace(0, 10, 100)
y = np.sin(x)

# Create figure
fig, ax = plt.subplots(figsize=(10, 6))

# Plot
ax.plot(x, y, 'b-', linewidth=2, label='sin(x)')

# Customize
ax.set_title('My Plot', fontsize=14)
ax.set_xlabel('X Axis')
ax.set_ylabel('Y Axis')
ax.set_xlim(0, 10)
ax.set_ylim(-1.5, 1.5)
ax.legend(loc='upper right')
ax.grid(True, alpha=0.3)

# Save and show
plt.tight_layout()
plt.savefig('plot.png', dpi=300)
plt.show()
```
