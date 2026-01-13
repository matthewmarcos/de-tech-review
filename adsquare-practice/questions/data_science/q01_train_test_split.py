"""
Question: Data Science - Train/Test Split
Difficulty: Easy
Time: 2 minutes
"""

print("="*70)
print("QUESTION: Train/Test Split")
print("="*70)
print()
print("How do you split data into 80% training and 20% testing sets?")
print()
print("Options:")
print("  A) train_test_split(X, y, train_size=0.8)")
print("  B) train_test_split(X, y, test_size=0.2)")
print("  C) train_test_split(X, y, split=0.8)")
print("  D) Both A and B are correct")
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "D"
EXPLANATION = """
The correct answer is D: Both A and B are correct

sklearn.model_selection.train_test_split() accepts:
- test_size: Proportion for test set (0.2 = 20% test)
- train_size: Proportion for train set (0.8 = 80% train)
- Either one works; the other is inferred

Common usage:

from sklearn.model_selection import train_test_split

# Method 1: Specify test size
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Method 2: Specify train size
X_train, X_test, y_train, y_test = train_test_split(
    X, y, train_size=0.8, random_state=42
)

Important parameters:
- random_state: Seed for reproducibility
- shuffle: Whether to shuffle before splitting (default: True)
- stratify: Maintain class proportions (e.g., stratify=y)

Why C is wrong:
- No 'split' parameter exists

COMMON GOTCHA: Forgetting random_state leads to different splits each run!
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
from sklearn.model_selection import train_test_split
import numpy as np

X = np.array([[1, 2], [3, 4], [5, 6], [7, 8], [9, 10]])
y = np.array([0, 0, 1, 1, 1])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(f"Training set size: {len(X_train)}")  # 4
print(f"Test set size: {len(X_test)}")        # 1
""")
