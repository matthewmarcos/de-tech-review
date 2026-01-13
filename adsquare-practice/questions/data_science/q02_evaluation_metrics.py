"""
Question: Data Science - Evaluation Metrics
Difficulty: Medium
Time: 2 minutes
"""

print("="*70)
print("QUESTION: Evaluation Metrics")
print("="*70)
print()
print("What is the difference between MAE, RMSE, and R²?")
print()
print("Options:")
print("  A) All three measure classification accuracy")
print("  B) MAE = Mean Absolute Error, RMSE = Root Mean Squared Error, R² = Coefficient of Determination")
print("  C) MAE is for regression, RMSE is for classification, R² is for clustering")
print("  D) They are interchangeable metrics for any ML task")
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: MAE = Mean Absolute Error, RMSE = Root Mean Squared Error,
R² = Coefficient of Determination

All three are REGRESSION metrics (continuous target variable):

MAE (Mean Absolute Error):
- Average of absolute differences: |actual - predicted|
- Same units as target variable
- Less sensitive to outliers
- Formula: (1/n) * Σ|y - ŷ|

RMSE (Root Mean Squared Error):
- Square root of average squared differences
- Same units as target variable
- MORE sensitive to outliers (squares penalize large errors)
- Formula: √[(1/n) * Σ(y - ŷ)²]

R² (Coefficient of Determination):
- Proportion of variance explained by model
- Ranges from -∞ to 1 (1 = perfect, 0 = baseline, negative = worse than baseline)
- Unitless (easy to compare across problems)
- Formula: 1 - [Σ(y - ŷ)² / Σ(y - ȳ)²]

When to use each:
- MAE: When outliers shouldn't dominate, interpretable errors
- RMSE: When large errors are particularly bad
- R²: When comparing models, explaining variance

Why other answers are wrong:
- A) These are regression metrics, not classification
- C) All three are for regression
- D) Not interchangeable; each measures different aspects

COMMON GOTCHA: Confusing regression vs classification metrics!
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
print("""
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np

y_true = np.array([3, 5, 2, 7, 9])
y_pred = np.array([2.5, 5.5, 2, 8, 8])

mae = mean_absolute_error(y_true, y_pred)
rmse = np.sqrt(mean_squared_error(y_true, y_pred))
r2 = r2_score(y_true, y_pred)

print(f"MAE:  {mae:.3f}")   # 0.600
print(f"RMSE: {rmse:.3f}")  # 0.707
print(f"R²:   {r2:.3f}")    # 0.912
""")
