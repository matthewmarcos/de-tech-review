"""
Question: Data Science - Correlation
Difficulty: Easy
Time: 2 minutes
"""

import pandas as pd
import numpy as np

print("="*70)
print("QUESTION: Correlation Matrix")
print("="*70)
print()
print("How do you calculate the correlation matrix for a DataFrame?")
print()
print("Options:")
print("  A) df.correlation()")
print("  B) df.corr()")
print("  C) pd.correlate(df)")
print("  D) df.cov()")
print()

# Create sample data
np.random.seed(42)
sample_df = pd.DataFrame({
    'height': np.random.normal(170, 10, 100),
    'weight': np.random.normal(70, 15, 100),
    'age': np.random.randint(20, 60, 100)
})

print("Sample data:")
print(sample_df.head())
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: df.corr()

df.corr() returns:
- Correlation matrix (pairwise correlations between all numeric columns)
- Values range from -1 to 1
- Default method: Pearson correlation

Interpretation:
- 1.0: Perfect positive correlation
- 0.0: No correlation
- -1.0: Perfect negative correlation

Correlation methods:
- df.corr(method='pearson')   # Linear relationship (default)
- df.corr(method='spearman')  # Monotonic relationship (rank-based)
- df.corr(method='kendall')   # Ordinal association

Related functions:
- df.cov(): Covariance matrix (not normalized, different scale)
- df['col1'].corr(df['col2']): Correlation between two specific columns

Why other answers are wrong:
- A) No correlation() method exists
- C) No pd.correlate() function exists
- D) cov() calculates covariance, not correlation

COMMON GOTCHA: Confusing correlation (normalized, -1 to 1) with covariance (raw scale)!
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
print("Demonstration:")
print()
print("df.corr() output:")
print(sample_df.corr())
print()
print("Compare with df.cov() (covariance - different scale):")
print(sample_df.cov())
