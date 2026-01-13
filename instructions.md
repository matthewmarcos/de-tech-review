# CURSOR AI PROMPT: Adsquare Quiz Practice Environment

**Copy this entire prompt into Cursor AI. It will generate all the files automatically.**

---

## CONTEXT: What You're Building

You are creating a practice environment for **Adsquare's Data Analytics Engineer technical quiz**. Based on Glassdoor reviews from actual candidates who took this quiz, here's what we know:

### Quiz Format (Confirmed by Candidates)
- **6 separate quizzes** (not one combined test)
- Each quiz is **8-10 minutes** (total ~50-60 minutes)
- Sent **BEFORE HR interview** as pre-screen filter
- Topics: Data Analytics Engineering, Data Analytics, Data Science, dbt, pandas, matplotlib
- **Heavy focus on EXACT SYNTAX**, not conceptual understanding
- Examples from reviews:
  - "Given a pandas DataFrame 'df' with five float columns, the matplotlib command pyplot.plot(df) will..."
  - "A correctly and well-defined timestamp is for example..."
  - "Which are valid ways to use ChatGPT to improve productivity in a data science workflow?"

### Quiz Question Nature (Based on Reviews)
1. **Syntax recall questions** - "Which of these is the correct syntax for X?"
2. **Output prediction questions** - "Given this DataFrame, what does plt.plot(df) produce?"
3. **Multiple choice** with 4-5 options
4. **"Select all that apply"** questions (common for ChatGPT/AI productivity)
5. **Format identification** (especially for timestamps)
6. **Gotcha questions** testing common mistakes (&/and, merge/join, deprecated functions)

---

## PROJECT STRUCTURE

Generate this exact structure:

```
adsquare-practice/
├── venv/                          # Virtual environment (create this first)
├── requirements.txt
├── setup.sh                       # Automated setup script
├── README.md                      # Usage instructions
├── data/
│   ├── users.csv                  # 8 rows
│   ├── transactions.csv           # 10 rows
│   └── events.csv                 # 10 rows
├── questions/
│   ├── pandas/
│   │   ├── q01_boolean_filtering.py
│   │   ├── q02_groupby_agg.py
│   │   ├── q03_merge_vs_join.py
│   │   ├── q04_fillna_dropna.py
│   │   ├── q05_apply_vs_map.py
│   │   ├── q06_reset_index.py
│   │   ├── q07_pivot_vs_pivot_table.py
│   │   ├── q08_concat_append.py
│   │   ├── q09_nan_handling.py
│   │   ├── q10_read_csv_optimization.py
│   │   ├── q11_query_vs_boolean.py
│   │   ├── q12_loc_iloc_at.py
│   │   ├── q13_rename_columns.py
│   │   ├── q14_sort_values.py
│   │   └── q15_duplicates.py
│   ├── matplotlib/
│   │   ├── q01_plot_dataframe.py           # CRITICAL - mentioned in review
│   │   ├── q02_line_plot.py
│   │   ├── q03_bar_chart.py
│   │   ├── q04_scatter_plot.py
│   │   ├── q05_histogram.py
│   │   ├── q06_subplots.py
│   │   ├── q07_multiple_lines.py
│   │   ├── q08_customization.py
│   │   ├── q09_legends_labels.py
│   │   └── q10_figure_size.py
│   ├── datetime/
│   │   ├── q01_timestamp_formats.py        # CRITICAL - mentioned in review
│   │   ├── q02_extract_components.py
│   │   ├── q03_timezone_conversion.py
│   │   ├── q04_date_filtering.py
│   │   ├── q05_timedelta_vs_dateoffset.py
│   │   ├── q06_resampling.py
│   │   ├── q07_dt_accessor.py
│   │   ├── q08_naive_vs_aware.py
│   │   ├── q09_date_arithmetic.py
│   │   └── q10_iso_formats.py
│   ├── dbt/
│   │   ├── q01_ref_vs_source.md
│   │   ├── q02_incremental_models.md
│   │   ├── q03_tests.md
│   │   ├── q04_macros.md
│   │   ├── q05_run_vs_run_operation.md
│   │   ├── q06_materializations.md
│   │   ├── q07_jinja_syntax.md
│   │   ├── q08_snapshots.md
│   │   ├── q09_seeds.md
│   │   └── q10_project_structure.md
│   ├── chatgpt_ai/
│   │   ├── q01_valid_uses.md              # CRITICAL - mentioned in review
│   │   ├── q02_invalid_uses.md
│   │   ├── q03_code_review.md
│   │   ├── q04_debugging.md
│   │   └── q05_productivity_workflow.md
│   └── data_science/
│       ├── q01_train_test_split.py
│       ├── q02_evaluation_metrics.py
│       ├── q03_descriptive_stats.py
│       ├── q04_correlation.py
│       └── q05_basic_ml.py
└── playground.py                   # Open sandbox for experimentation
```

---

## DETAILED SPECIFICATIONS

### 1. requirements.txt
```txt
pandas==2.1.4
numpy==1.26.2
matplotlib==3.8.2
```

### 2. setup.sh
```bash
#!/bin/bash
# Adsquare Quiz Practice - Automated Setup

echo "=========================================="
echo "Adsquare Quiz Practice Environment Setup"
echo "=========================================="

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate  # For Mac/Linux
# On Windows: venv\Scripts\activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "📚 Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "✅ Setup complete!"
echo ""
echo "To activate the environment:"
echo "  source venv/bin/activate  # Mac/Linux"
echo "  venv\\Scripts\\activate    # Windows"
echo ""
echo "To start practicing:"
echo "  python playground.py"
echo "  python questions/pandas/q01_boolean_filtering.py"
echo ""
```

### 3. Mock Data Files (SMALL - 5-10 rows each)

**data/users.csv:**
```csv
user_id,country,signup_date,age,platform
1,DE,2024-01-15,28,iOS
2,US,2024-02-20,35,Android
3,DE,2024-03-10,42,Web
4,FR,2024-01-25,31,iOS
5,UK,2024-04-05,29,Android
6,DE,2024-02-14,38,Web
7,ES,2024-03-20,45,iOS
8,US,2024-01-30,33,Android
```

**data/transactions.csv:**
```csv
transaction_id,user_id,amount,timestamp,status,payment_method
101,1,29.99,2024-06-01T10:30:00Z,completed,credit_card
102,2,49.99,2024-06-01T11:45:00Z,completed,paypal
103,1,19.99,2024-06-02T09:15:00Z,pending,credit_card
104,3,99.99,2024-06-02T14:20:00Z,completed,bank_transfer
105,4,15.50,2024-06-03T16:00:00Z,failed,credit_card
106,2,75.00,2024-06-03T10:30:00Z,completed,paypal
107,5,120.00,2024-06-04T12:00:00Z,completed,credit_card
108,6,45.99,2024-06-04T15:30:00Z,completed,bank_transfer
109,3,,2024-06-05T09:00:00Z,failed,credit_card
110,7,85.50,2024-06-05T11:15:00Z,completed,paypal
```

**data/events.csv:**
```csv
event_id,user_id,event_type,timestamp,device_type,location_lat,location_lon
1001,1,page_view,2024-06-01T10:00:00Z,mobile,52.5200,13.4050
1002,1,click,2024-06-01T10:05:00Z,mobile,52.5200,13.4050
1003,2,impression,2024-06-01T11:00:00Z,desktop,40.7128,-74.0060
1004,3,page_view,2024-06-02T09:00:00Z,tablet,52.5200,13.4050
1005,4,conversion,2024-06-02T14:00:00Z,mobile,48.8566,2.3522
1006,2,click,2024-06-03T10:00:00Z,desktop,40.7128,-74.0060
1007,5,page_view,2024-06-04T12:00:00Z,mobile,51.5074,-0.1278
1008,6,impression,2024-06-04T15:00:00Z,desktop,52.5200,13.4050
1009,3,conversion,2024-06-05T09:00:00Z,tablet,52.5200,13.4050
1010,7,click,2024-06-05T11:00:00Z,mobile,40.4168,-3.7038
```

---

## QUESTION FILE TEMPLATE

**Each question file should follow this structure:**

```python
"""
Question: [Topic] - [Specific Concept]
Difficulty: [Easy/Medium/Hard]
Time: [Estimated time in minutes]
"""

import pandas as pd
import matplotlib.pyplot as plt  # if needed

# Load data
users = pd.read_csv('../../data/users.csv')
transactions = pd.read_csv('../../data/transactions.csv')
events = pd.read_csv('../../data/events.csv')

print("="*70)
print("QUESTION: [Question title]")
print("="*70)
print()
print("[Question text - be very specific about what output is expected]")
print()
print("Example: Given the DataFrame 'users', what will this code produce?")
print("  users[(users['country'] == 'DE') & (users['age'] > 30)]")
print()
print("Options:")
print("  A) [Option A]")
print("  B) [Option B]")
print("  C) [Option C]")
print("  D) [Option D]")
print()

# Show relevant data
print("Data preview:")
print(users)
print()

# YOUR ANSWER HERE
answer = ""  # Fill this in: "A", "B", "C", or "D"

# SOLUTION SECTION (hidden until needed)
CORRECT_ANSWER = "B"
EXPLANATION = """
[Detailed explanation of why the correct answer is correct,
and why the other answers are wrong. Include common gotchas.]
"""

# Check answer
if input("Press ENTER to see solution..."):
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
    # [Include working code that demonstrates the answer]
```

---

## EXHAUSTIVE QUESTION CATALOG

Generate files for ALL these specific questions:

### pandas Questions (15 files)

**questions/pandas/q01_boolean_filtering.py**
- Question: "What is correct syntax for filtering users from Germany with age > 30?"
- Options test: & vs and, parentheses requirement
- Common gotcha: Using `and` instead of `&`

**questions/pandas/q02_groupby_agg.py**
- Question: "Which syntax correctly aggregates sum AND mean on same column?"
- Options test: dict syntax `{'col': ['sum', 'mean']}` vs named agg
- Common gotcha: Trying to chain `.sum().mean()`

**questions/pandas/q03_merge_vs_join.py**
- Question: "What's the key difference between df1.merge(df2) and df1.join(df2)?"
- Options test: merge works on columns, join expects df2 to have index
- Common gotcha: Using join() when you need merge()

**questions/pandas/q04_fillna_dropna.py**
- Question: "How do you fill NaN values in column 'amount' with 0?"
- Options test: `df['amount'].fillna(0)` vs `df.fillna({'amount': 0})`
- Common gotcha: Forgetting to assign result back

**questions/pandas/q05_apply_vs_map.py**
- Question: "When should you use .map() vs .apply() on a Series?"
- Options test: map for element-wise, apply for row/column operations
- Common gotcha: Using apply when map is sufficient (slower)

**questions/pandas/q06_reset_index.py**
- Question: "What does df.reset_index() return WITHOUT drop=True?"
- Options test: Index becomes column vs index is dropped
- Common gotcha: Not knowing index becomes a column

**questions/pandas/q07_pivot_vs_pivot_table.py**
- Question: "When MUST you use pivot_table instead of pivot?"
- Options test: When duplicate (index, column) pairs exist
- Common gotcha: Using pivot with duplicates causes error

**questions/pandas/q08_concat_append.py**
- Question: "What's the recommended way to stack DataFrames in pandas 2.0+?"
- Options test: pd.concat() vs df.append() (deprecated)
- Common gotcha: Using deprecated append()

**questions/pandas/q09_nan_handling.py**
- Question: "What happens when you filter df[df['col'] > 5] if col contains NaN?"
- Options test: NaN rows are excluded (comparison returns False)
- Common gotcha: Expecting NaN to pass through filter

**questions/pandas/q10_read_csv_optimization.py**
- Question: "How to reduce memory when reading CSV with 1M rows?"
- Options test: dtype, usecols, parse_dates parameters
- Common gotcha: Loading everything without optimization

**questions/pandas/q11_query_vs_boolean.py**
- Question: "What's the difference between df.query() and df[]?"
- Options test: query uses string expressions, df[] uses boolean indexing
- Common gotcha: Mixing up syntax between the two

**questions/pandas/q12_loc_iloc_at.py**
- Question: "When do you use .loc vs .iloc vs .at?"
- Options test: loc=label-based, iloc=integer-based, at=scalar access
- Common gotcha: Using iloc with column names

**questions/pandas/q13_rename_columns.py**
- Question: "How to rename column 'old_name' to 'new_name'?"
- Options test: df.rename(columns={'old': 'new'}) syntax
- Common gotcha: Forgetting inplace=True or reassignment

**questions/pandas/q14_sort_values.py**
- Question: "How to sort by multiple columns (country asc, age desc)?"
- Options test: sort_values(['country', 'age'], ascending=[True, False])
- Common gotcha: Single boolean for multiple columns

**questions/pandas/q15_duplicates.py**
- Question: "How to remove duplicate rows keeping first occurrence?"
- Options test: drop_duplicates(keep='first')
- Common gotcha: duplicated() vs drop_duplicates()

### matplotlib Questions (10 files)

**questions/matplotlib/q01_plot_dataframe.py** ⭐ **CRITICAL**
- Question: "Given DataFrame with 5 float columns, what does plt.plot(df) produce?"
- Answer: Plots all 5 columns as separate lines, automatic colors, index as x-axis
- Common gotcha: Expecting error or single line

**questions/matplotlib/q02_line_plot.py**
- Question: "How to create line plot with circular markers?"
- Options test: marker='o' parameter
- Common gotcha: Wrong marker syntax

**questions/matplotlib/q03_bar_chart.py**
- Question: "What's the function for vertical bar chart?"
- Options test: plt.bar() vs plt.barh()
- Common gotcha: Confusing bar vs barh

**questions/matplotlib/q04_scatter_plot.py**
- Question: "What parameter controls point size in scatter plot?"
- Options test: s parameter (not size)
- Common gotcha: Using wrong parameter name

**questions/matplotlib/q05_histogram.py**
- Question: "How to create histogram with 20 bins?"
- Options test: bins=20 parameter
- Common gotcha: Bins vs range parameter

**questions/matplotlib/q06_subplots.py**
- Question: "How to create 2x2 subplot grid?"
- Options test: plt.subplots(2, 2) syntax
- Common gotcha: Row, col order

**questions/matplotlib/q07_multiple_lines.py**
- Question: "How to plot multiple lines on same axes?"
- Options test: Multiple plt.plot() calls or plt.plot(df)
- Common gotcha: Creating multiple figures instead

**questions/matplotlib/q08_customization.py**
- Question: "How to change line color to red?"
- Options test: color='red' or color='r'
- Common gotcha: Wrong parameter name

**questions/matplotlib/q09_legends_labels.py**
- Question: "How to add axis labels?"
- Options test: plt.xlabel(), plt.ylabel()
- Common gotcha: Wrong function names

**questions/matplotlib/q10_figure_size.py**
- Question: "How to set figure size to 10x6 inches?"
- Options test: figsize=(10, 6) in plt.figure() or plt.subplots()
- Common gotcha: Width, height order

### datetime Questions (10 files)

**questions/datetime/q01_timestamp_formats.py** ⭐ **CRITICAL**
- Question: "Which timestamp format is ISO 8601 compliant and well-defined?"
- Options: '2024-01-15', '01/15/2024', '2024-01-15T14:30:00Z', etc.
- Answer: ISO 8601 with timezone (T separator, Z for UTC)
- Common gotcha: Ambiguous formats like '01/15/2024'

**questions/datetime/q02_extract_components.py**
- Question: "How to extract year from datetime column?"
- Options test: df['date'].dt.year
- Common gotcha: Forgetting .dt accessor

**questions/datetime/q03_timezone_conversion.py**
- Question: "Difference between tz_localize() and tz_convert()?"
- Options test: localize assigns tz to naive, convert changes existing tz
- Common gotcha: Mixing up the two

**questions/datetime/q04_date_filtering.py**
- Question: "How to filter rows where date is in June 2024?"
- Options test: Boolean comparison syntax
- Common gotcha: Date string format

**questions/datetime/q05_timedelta_vs_dateoffset.py**
- Question: "Difference between Timedelta and DateOffset?"
- Options test: Fixed duration vs calendar-aware
- Common gotcha: Using wrong one for month arithmetic

**questions/datetime/q06_resampling.py**
- Question: "How to resample time series to daily frequency?"
- Options test: resample('D')
- Common gotcha: Frequency code syntax

**questions/datetime/q07_dt_accessor.py**
- Question: "What does .dt accessor do?"
- Options test: Access datetime properties on Series
- Common gotcha: Trying to use on non-datetime Series

**questions/datetime/q08_naive_vs_aware.py**
- Question: "What's a timezone-aware datetime?"
- Options test: Has timezone info vs doesn't
- Common gotcha: Mixing aware and naive

**questions/datetime/q09_date_arithmetic.py**
- Question: "How to add 7 days to date column?"
- Options test: + pd.Timedelta(days=7)
- Common gotcha: Using wrong arithmetic

**questions/datetime/q10_iso_formats.py**
- Question: "Which is valid ISO 8601 format?"
- Options test: Recognizing standard formats
- Common gotcha: Non-standard formats

### dbt Questions (10 markdown files)

**questions/dbt/q01_ref_vs_source.md**
- Question: "When do you use {{ ref() }} vs {{ source() }}?"
- Answer: ref for dbt models, source for raw tables
- Common gotcha: Hard-coding table names

**questions/dbt/q02_incremental_models.md**
- Question: "What's required for incremental model?"
- Answer: is_incremental() check, unique_key config
- Common gotcha: Forgetting is_incremental() check

**questions/dbt/q03_tests.md**
- Question: "Which are built-in dbt tests?"
- Answer: unique, not_null, accepted_values, relationships
- Common gotcha: Thinking there are more built-ins

**questions/dbt/q04_macros.md**
- Question: "How to call a dbt macro?"
- Answer: {{ macro_name(args) }}
- Common gotcha: Using {% %} to call (that's for definition)

**questions/dbt/q05_run_vs_run_operation.md**
- Question: "When to use dbt run vs dbt run-operation?"
- Answer: run for models, run-operation for procedural SQL
- Common gotcha: Trying to run models with run-operation

**questions/dbt/q06_materializations.md**
- Question: "What are dbt materialization types?"
- Answer: table, view, incremental, ephemeral
- Common gotcha: Not knowing all four types

**questions/dbt/q07_jinja_syntax.md**
- Question: "Difference between {{ }} and {% %}?"
- Answer: {{ }} for expressions, {% %} for statements
- Common gotcha: Mixing them up

**questions/dbt/q08_snapshots.md**
- Question: "What are dbt snapshots for?"
- Answer: Tracking slowly changing dimensions (SCD Type 2)
- Common gotcha: Confusing with regular models

**questions/dbt/q09_seeds.md**
- Question: "When to use dbt seeds?"
- Answer: Small static CSV files for lookups
- Common gotcha: Using for large data

**questions/dbt/q10_project_structure.md**
- Question: "What goes in models/ vs macros/ vs tests/?"
- Answer: SQL models, reusable macros, custom tests
- Common gotcha: Wrong directory for files

### ChatGPT/AI Questions (5 markdown files)

**questions/chatgpt_ai/q01_valid_uses.md** ⭐ **CRITICAL**
- Question: "Which are valid ways to use ChatGPT in data science? (Select all)"
- Options:
  - ✅ Generate boilerplate pandas code
  - ✅ Explain error messages
  - ✅ Create synthetic test data
  - ✅ Draft documentation
  - ❌ Use AI code directly in production without review
  - ❌ Trust AI for security-sensitive operations
- Common gotcha: Not recognizing risky uses

**questions/chatgpt_ai/q02_invalid_uses.md**
- Question: "Which AI uses are risky or inappropriate?"
- Answer: Production without review, security operations, assuming AI knows your schema
- Common gotcha: Over-trusting AI output

**questions/chatgpt_ai/q03_code_review.md**
- Question: "How should you handle AI-generated code?"
- Answer: Always review, test, validate; AI as assistant not replacement
- Common gotcha: Blindly trusting output

**questions/chatgpt_ai/q04_debugging.md**
- Question: "Valid use of ChatGPT for debugging?"
- Answer: Explaining error messages, suggesting approaches to investigate
- Common gotcha: Expecting AI to debug without context

**questions/chatgpt_ai/q05_productivity_workflow.md**
- Question: "How to integrate AI into workflow?"
- Answer: Boilerplate, documentation, tests, regex, NOT as source of truth
- Common gotcha: Using AI for critical decisions

### Data Science Questions (5 files)

**questions/data_science/q01_train_test_split.py**
- Question: "How to split data 80/20 for train/test?"
- Answer: train_test_split(X, y, test_size=0.2)
- Common gotcha: Wrong parameter names

**questions/data_science/q02_evaluation_metrics.py**
- Question: "Difference between MAE, RMSE, R²?"
- Answer: Mean absolute error, root mean squared error, coefficient of determination
- Common gotcha: Not knowing what they measure

**questions/data_science/q03_descriptive_stats.py**
- Question: "How to get summary statistics?"
- Answer: df.describe()
- Common gotcha: Wrong method name

**questions/data_science/q04_correlation.py**
- Question: "How to calculate correlation matrix?"
- Answer: df.corr()
- Common gotcha: Wrong method name

**questions/data_science/q05_basic_ml.py**
- Question: "Basic ML workflow order?"
- Answer: fit(X_train, y_train), predict(X_test), evaluate
- Common gotcha: Predicting before fitting

---

## PLAYGROUND FILE

**playground.py:**
```python
"""
Adsquare Quiz Practice - Playground
Open sandbox for experimentation with mock AdTech data.

Run: python playground.py
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load small mock data (8-10 rows each)
print("Loading mock AdTech data...")
users = pd.read_csv('data/users.csv')
transactions = pd.read_csv('data/transactions.csv')
events = pd.read_csv('data/events.csv')

# Parse timestamps
transactions['timestamp'] = pd.to_datetime(transactions['timestamp'])
events['timestamp'] = pd.to_datetime(events['timestamp'])
users['signup_date'] = pd.to_datetime(users['signup_date'])

print("\n" + "="*70)
print("ADSQUARE QUIZ PRACTICE PLAYGROUND")
print("="*70)

print("\nDatasets loaded:")
print(f"  users:        {len(users)} rows")
print(f"  transactions: {len(transactions)} rows")
print(f"  events:       {len(events)} rows")

print("\nAvailable DataFrames:")
print("  users        - User demographic data (country, age, platform)")
print("  transactions - Transaction records (amount, status, payment_method)")
print("  events       - Event tracking (event_type, device_type, location)")

print("\nQuick previews:")
print("\nusers:")
print(users)

print("\ntransactions:")
print(transactions)

print("\nevents:")
print(events.head())

print("\n" + "="*70)
print("START EXPERIMENTING BELOW")
print("="*70)
print()

# EXPERIMENT HERE
# Examples:
#
# # Example 1: Revenue by country
# revenue_by_country = (
#     transactions[transactions['status'] == 'completed']
#     .merge(users, on='user_id')
#     .groupby('country')['amount']
#     .sum()
# )
# print(revenue_by_country)
#
# # Example 2: Plot events over time
# events.groupby(events['timestamp'].dt.date).size().plot()
# plt.title('Events per Day')
# plt.show()
#
# # Example 3: Filter and aggregate
# german_users = users[users['country'] == 'DE']
# print(f"German users: {len(german_users)}")
```

---

## README.md

```markdown
# Adsquare Quiz Practice Environment

Practice environment for Adsquare's Data Analytics Engineer technical quiz.

## Based on Real Candidate Feedback

From Glassdoor reviews (July 2024):
- **6 separate quizzes** (8-10 minutes each)
- **Topics**: pandas, matplotlib, datetime, dbt, ChatGPT/AI, data science basics
- **Focus**: Exact syntax, not concepts
- **Sent before HR interview** as pre-screen filter

## Setup

```bash
# Run setup script
bash setup.sh

# Or manually:
python3 -m venv venv
source venv/bin/activate  # Mac/Linux
pip install -r requirements.txt
```

## Usage

### Playground (Free experimentation)
```bash
python playground.py
```

### Practice Questions (One file per question)
```bash
# pandas questions
python questions/pandas/q01_boolean_filtering.py
python questions/pandas/q02_groupby_agg.py

# matplotlib questions
python questions/matplotlib/q01_plot_dataframe.py  # CRITICAL

# datetime questions
python questions/datetime/q01_timestamp_formats.py  # CRITICAL

# View dbt and ChatGPT/AI questions
cat questions/dbt/q01_ref_vs_source.md
cat questions/chatgpt_ai/q01_valid_uses.md  # CRITICAL
```

### Mock Data
- **users.csv**: 8 rows (user demographics)
- **transactions.csv**: 10 rows (payment data)
- **events.csv**: 10 rows (event tracking)

Small datasets for easy verification and quick iteration.

## Question Types

Based on Glassdoor reviews:
1. **Syntax recall**: "Which is the correct syntax for X?"
2. **Output prediction**: "What does this code produce?"
3. **Multiple choice**: 4-5 options
4. **Select all that apply**: Common for AI/ChatGPT questions
5. **Gotcha questions**: Common mistakes (&/and, merge/join, deprecated functions)

## Critical Topics (From Reviews)

### 1. matplotlib + DataFrame
**Question example**: "Given DataFrame with 5 float columns, what does plt.plot(df) produce?"
**Practice**: `questions/matplotlib/q01_plot_dataframe.py`

### 2. Timestamp Formats
**Question example**: "Which is a correctly and well-defined timestamp?"
**Practice**: `questions/datetime/q01_timestamp_formats.py`

### 3. ChatGPT/AI Productivity
**Question example**: "Which are valid ways to use ChatGPT in data science workflow?"
**Practice**: `questions/chatgpt_ai/q01_valid_uses.md`

## Tips

1. **Trust your experience** - You've used this syntax for 8 years
2. **Watch for gotchas** - & vs and, merge vs join, deprecated functions
3. **Read carefully** - They test exact syntax, not concepts
4. **Don't overthink** - First instinct is usually correct

Good luck! 🚀
```

---

## FINAL INSTRUCTIONS FOR CURSOR

1. **Create the virtual environment first**: `python3 -m venv venv`

2. **Generate ALL 55 question files** (15 pandas + 10 matplotlib + 10 datetime + 10 dbt + 5 AI + 5 data science)

3. **For Python question files (.py)**:
   - Follow the template structure exactly
   - Include data loading (small datasets)
   - Print question with options A/B/C/D
   - Show relevant data preview
   - Hide solution until ENTER pressed
   - Include working code demonstration

4. **For Markdown question files (.md)** (dbt, ChatGPT/AI):
   - Clear question with options
   - Detailed explanation with common gotchas
   - Examples where applicable

5. **Ensure CSV files match the specifications exactly** (8-10 rows, specific columns)

6. **Make setup.sh executable**

7. **Create playground.py as an interactive, welcoming entry point**

---

**Copy everything above into Cursor AI and it will generate the complete project.**