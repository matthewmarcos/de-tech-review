"""
Question: Data Science - Basic ML Workflow
Difficulty: Easy
Time: 2 minutes
"""

print("="*70)
print("QUESTION: Basic ML Workflow Order")
print("="*70)
print()
print("What is the correct order of operations for training and evaluating a model?")
print()
print("Options:")
print("  A) predict(X_test) → fit(X_train, y_train) → evaluate")
print("  B) fit(X_train, y_train) → predict(X_test) → evaluate")
print("  C) evaluate → fit(X_train, y_train) → predict(X_test)")
print("  D) fit(X_test, y_test) → predict(X_train) → evaluate")
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION
CORRECT_ANSWER = "B"
EXPLANATION = """
The correct answer is B: fit(X_train, y_train) → predict(X_test) → evaluate

The ML workflow:

1. SPLIT data into train and test sets
2. FIT model on TRAINING data: model.fit(X_train, y_train)
3. PREDICT on TEST data: y_pred = model.predict(X_test)
4. EVALUATE predictions: metric(y_test, y_pred)

Why this order matters:
- Model learns patterns from training data (fit)
- Model applies learned patterns to new data (predict)
- We measure performance on unseen data (evaluate)

Complete example:
```python
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# 1. Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# 2. Fit
model = LinearRegression()
model.fit(X_train, y_train)

# 3. Predict
y_pred = model.predict(X_test)

# 4. Evaluate
mse = mean_squared_error(y_test, y_pred)
```

Why other answers are wrong:
- A) Can't predict before fitting (model hasn't learned anything)
- C) Can't evaluate before having predictions
- D) Should fit on TRAINING, predict on TEST (not reversed!)

COMMON GOTCHA: Fitting on test data or predicting on training data!
This causes data leakage and overly optimistic results.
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
print("Visual workflow:")
print()
print("""
┌─────────────────────────────────────────────────────────────┐
│                    ML WORKFLOW ORDER                        │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│   Data                                                      │
│     │                                                       │
│     ▼                                                       │
│   ┌─────────────┐                                           │
│   │ Train/Test  │  train_test_split(X, y)                  │
│   │   Split     │                                           │
│   └──────┬──────┘                                           │
│          │                                                  │
│    ┌─────┴─────┐                                            │
│    ▼           ▼                                            │
│ X_train     X_test                                          │
│ y_train     y_test                                          │
│    │           │                                            │
│    ▼           │                                            │
│ ┌──────┐       │                                            │
│ │ FIT  │       │  model.fit(X_train, y_train)              │
│ └──┬───┘       │                                            │
│    │           │                                            │
│    ▼           ▼                                            │
│ ┌─────────────────┐                                         │
│ │    PREDICT      │  y_pred = model.predict(X_test)        │
│ └────────┬────────┘                                         │
│          │                                                  │
│          ▼                                                  │
│ ┌─────────────────┐                                         │
│ │    EVALUATE     │  score = metric(y_test, y_pred)        │
│ └─────────────────┘                                         │
│                                                             │
└─────────────────────────────────────────────────────────────┘
""")
