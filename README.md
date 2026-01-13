# Adsquare Data Analytics Engineer - Quiz Practice Environment

> **Practice environment based on real Glassdoor reviews from candidates who took Adsquare's technical quiz in 2024**

A comprehensive practice suite with 55+ targeted questions covering pandas, matplotlib, datetime, dbt, AI productivity, and data science basics.

---

## 🎯 What Is This?

This repository helps you prepare for **Adsquare's Data Analytics Engineer technical quiz** - a 50-minute, 6-part assessment sent **before the HR interview** as a pre-screen filter.

### Quiz Format (from Glassdoor Reviews, July 2024)

- **6 separate quizzes** (not one combined test)
- **8-10 minutes each** (total ~50-60 minutes)
- **Sent via email before HR screen**
- **Topics**: Data Analytics Engineering, Data Analytics, Data Science, dbt, pandas, matplotlib
- **Focus**: **EXACT SYNTAX**, not conceptual understanding
- **Question types**: Multiple choice (4-5 options), "select all that apply", output prediction

### Actual Questions From Reviews

1. **"Given a pandas DataFrame 'df' with five float columns, the matplotlib command `pyplot.plot(df)` will..."**
   - Tests: Understanding how matplotlib handles multi-column DataFrames

2. **"A correctly and well-defined timestamp is for example..."**
   - Tests: ISO 8601 format recognition, timezone awareness

3. **"Which are valid ways to use ChatGPT to improve productivity in a data science workflow?"**
   - Tests: Understanding appropriate AI usage (multiple select)

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- 10 minutes of setup time

### Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd adsquare-practice

# Run automated setup script
bash setup.sh

# Or set up manually:
python3 -m venv venv
source venv/bin/activate  # Mac/Linux
# venv\Scripts\activate    # Windows
pip install -r requirements.txt
```

### First Steps

```bash
# 1. Open the playground to get familiar with the data
python playground.py

# 2. Start with critical questions (mentioned in Glassdoor reviews)
python questions/matplotlib/q01_plot_dataframe.py
python questions/datetime/q01_timestamp_formats.py
cat questions/chatgpt_ai/q01_valid_uses.md

# 3. Work through pandas basics (your strongest area)
python questions/pandas/q01_boolean_filtering.py
python questions/pandas/q02_groupby_agg.py
python questions/pandas/q03_merge_vs_join.py
```

---

## 📚 Repository Structure

```
adsquare-practice/
├── README.md                      # You are here
├── requirements.txt               # Python dependencies
├── setup.sh                       # Automated setup script
├── playground.py                  # Interactive sandbox for experimentation
├── data/                          # Mock AdTech datasets (small: 8-10 rows)
│   ├── users.csv                  # User demographics
│   ├── transactions.csv           # Payment transactions
│   └── events.csv                 # Event tracking data
└── questions/                     # Practice questions (55 total)
    ├── pandas/                    # 15 questions
    │   ├── q01_boolean_filtering.py
    │   ├── q02_groupby_agg.py
    │   ├── q03_merge_vs_join.py
    │   └── ... (12 more)
    ├── matplotlib/                # 10 questions
    │   ├── q01_plot_dataframe.py          # ⭐ CRITICAL
    │   ├── q02_line_plot.py
    │   └── ... (8 more)
    ├── datetime/                  # 10 questions
    │   ├── q01_timestamp_formats.py       # ⭐ CRITICAL
    │   ├── q02_extract_components.py
    │   └── ... (8 more)
    ├── dbt/                       # 10 questions (markdown)
    │   ├── q01_ref_vs_source.md
    │   ├── q02_incremental_models.md
    │   └── ... (8 more)
    ├── chatgpt_ai/                # 5 questions (markdown)
    │   ├── q01_valid_uses.md              # ⭐ CRITICAL
    │   ├── q02_invalid_uses.md
    │   └── ... (3 more)
    └── data_science/              # 5 questions
        ├── q01_train_test_split.py
        └── ... (4 more)
```

---

## 🎓 How to Use This Repository

### For Each Question File

Each `.py` file follows this pattern:

1. **Question is presented** with multiple choice options (A/B/C/D)
2. **Data preview** shows relevant mock data
3. **You think through the answer** (no code needed - just recall syntax)
4. **Press ENTER** to reveal solution with:
   - Correct answer
   - Detailed explanation
   - Common gotchas to watch out for
   - Working code demonstration

```bash
# Example: Boolean filtering question
python questions/pandas/q01_boolean_filtering.py

# Output:
# ======================================================================
# QUESTION: Boolean Filtering with Multiple Conditions
# ======================================================================
#
# Given the DataFrame 'users', what will this code produce?
#   users[(users['country'] == 'DE') & (users['age'] > 30)]
#
# Options:
#   A) SyntaxError - cannot use & operator
#   B) Filters German users over 30 years old
#   C) Returns all users (& is logical AND, includes both conditions)
#   D) TypeError - & requires parentheses around conditions
#
# [Press ENTER to see solution...]
```

### Study Strategies

#### Strategy 1: Topic-by-Topic Deep Dive (Recommended for First Pass)
```bash
# Day 1: pandas (2-3 hours)
python questions/pandas/q01_boolean_filtering.py
python questions/pandas/q02_groupby_agg.py
# ... continue through all 15 pandas questions

# Day 2: matplotlib + datetime (1.5 hours)
python questions/matplotlib/q01_plot_dataframe.py  # CRITICAL
# ... all matplotlib questions
python questions/datetime/q01_timestamp_formats.py  # CRITICAL
# ... all datetime questions

# Day 3: dbt + AI + data science (1 hour)
cat questions/dbt/q01_ref_vs_source.md
# ... continue through markdown files
```

#### Strategy 2: Critical Questions First (Best for Limited Time)
```bash
# Focus on questions actually mentioned in Glassdoor reviews (30 minutes)
python questions/matplotlib/q01_plot_dataframe.py
python questions/datetime/q01_timestamp_formats.py
cat questions/chatgpt_ai/q01_valid_uses.md

# Then cover common gotchas (1 hour)
python questions/pandas/q03_merge_vs_join.py      # merge vs join
python questions/pandas/q08_concat_append.py       # deprecated append()
python questions/pandas/q09_nan_handling.py        # NaN behavior
python questions/pandas/q06_reset_index.py         # reset_index gotcha
```

#### Strategy 3: Timed Simulation (Night Before Quiz)
```bash
# Simulate actual quiz conditions (8 minutes per section)

# Section 1: pandas (8 min for 5 questions)
time python questions/pandas/q01_boolean_filtering.py
time python questions/pandas/q02_groupby_agg.py
time python questions/pandas/q03_merge_vs_join.py
time python questions/pandas/q04_fillna_dropna.py
time python questions/pandas/q05_apply_vs_map.py

# Section 2: matplotlib (8 min for 5 questions)
time python questions/matplotlib/q01_plot_dataframe.py
# ... etc

# Goal: Answer each in <2 minutes, trust your instincts
```

---

## 📊 Mock Data Overview

All datasets are **intentionally small** (8-10 rows) for easy verification and quick scanning during practice.

### users.csv (8 rows)
```csv
user_id,country,signup_date,age,platform
1,DE,2024-01-15,28,iOS
2,US,2024-02-20,35,Android
3,DE,2024-03-10,42,Web
...
```

### transactions.csv (10 rows)
```csv
transaction_id,user_id,amount,timestamp,status,payment_method
101,1,29.99,2024-06-01T10:30:00Z,completed,credit_card
102,2,49.99,2024-06-01T11:45:00Z,completed,paypal
109,3,,2024-06-05T09:00:00Z,failed,credit_card  # <- NaN for testing
...
```

### events.csv (10 rows)
```csv
event_id,user_id,event_type,timestamp,device_type,location_lat,location_lon
1001,1,page_view,2024-06-01T10:00:00Z,mobile,52.5200,13.4050
...
```

**Why small datasets?**
- Quick to print and read in terminal
- Easy to verify expected output
- No performance concerns
- Focus on syntax, not scale

---

## 🎯 Question Coverage by Topic

### pandas (15 questions) - Your Strongest Area
- ✅ Boolean filtering (& vs and, parentheses)
- ✅ groupby + agg (dict syntax, multiple aggregations)
- ✅ merge vs join (column-based vs index-based)
- ✅ fillna / dropna (assignment, inplace)
- ✅ apply vs map (Series vs DataFrame operations)
- ✅ reset_index (drop=True behavior)
- ✅ pivot vs pivot_table (duplicates)
- ✅ concat (append is deprecated)
- ✅ NaN handling in filters
- ✅ read_csv optimization
- ✅ query() vs boolean indexing
- ✅ loc vs iloc vs at
- ✅ rename columns
- ✅ sort_values (multiple columns)
- ✅ duplicates (duplicated vs drop_duplicates)

### matplotlib (10 questions)
- ⭐ **CRITICAL**: plt.plot(df) with multiple columns
- ✅ Line plots with markers
- ✅ Bar charts
- ✅ Scatter plots
- ✅ Histograms
- ✅ Subplots (2x2 grids)
- ✅ Multiple lines on same axes
- ✅ Customization (colors, styles)
- ✅ Legends and labels
- ✅ Figure size control

### datetime (10 questions)
- ⭐ **CRITICAL**: ISO 8601 timestamp formats
- ✅ Extract components (.dt accessor)
- ✅ Timezone conversion (localize vs convert)
- ✅ Date filtering
- ✅ Timedelta vs DateOffset
- ✅ Resampling time series
- ✅ dt accessor usage
- ✅ Naive vs timezone-aware
- ✅ Date arithmetic
- ✅ ISO format recognition

### dbt (10 questions - markdown)
- ✅ {{ ref() }} vs {{ source() }}
- ✅ Incremental models (is_incremental)
- ✅ Built-in tests (unique, not_null, etc.)
- ✅ Macros (definition vs calling)
- ✅ dbt run vs dbt run-operation
- ✅ Materializations (table, view, incremental, ephemeral)
- ✅ Jinja syntax ({{ }} vs {% %})
- ✅ Snapshots (SCD Type 2)
- ✅ Seeds (static CSV files)
- ✅ Project structure (models, macros, tests)

### ChatGPT/AI Productivity (5 questions - markdown)
- ⭐ **CRITICAL**: Valid uses in data science workflow
- ✅ Invalid/risky uses
- ✅ Code review practices
- ✅ Debugging with AI
- ✅ Workflow integration

### Data Science Basics (5 questions)
- ✅ train_test_split
- ✅ Evaluation metrics (MAE, RMSE, R²)
- ✅ Descriptive statistics
- ✅ Correlation matrices
- ✅ Basic ML workflow (fit, predict, evaluate)

---

## 💡 Study Tips Based on Your Background

### Your Strengths (Leverage These)
✅ **8 years pandas experience** - Trust your muscle memory on syntax
✅ **Production dbt at scale** - 40+ models, 150+ tests (dbt section should be easy)
✅ **Daily BigQuery/Python work** - Syntax is fresh, not rusty
✅ **Led company-wide dbt implementation** - Deep understanding of workflow

### Areas to Refresh (30 minutes each)
⚠️ **matplotlib syntax** - You use it occasionally but not daily
  - Focus on: plt.plot(df) behavior, parameter names (marker, figsize)

⚠️ **Timestamp formats** - ISO 8601 recognition, timezone awareness
  - Focus on: Valid formats, tz_localize vs tz_convert

⚠️ **ChatGPT/AI productivity** - Common sense but know the "correct" answers
  - Focus on: Valid uses (boilerplate, documentation) vs risky uses (production without review)

### Common Gotchas to Watch For
🚨 **& vs and** in pandas filters - & requires parentheses, and doesn't work
🚨 **merge vs join** - merge works on columns, join expects index
🚨 **append() is deprecated** - use pd.concat() instead
🚨 **reset_index()** without drop=True makes index a column
🚨 **NaN in filters** - df[df['col'] > 5] excludes NaN rows
🚨 **.dt accessor** - Required for datetime operations on Series
🚨 **plt.plot(df)** - Plots ALL numeric columns as separate lines

---

## 🎯 Test-Taking Strategy

### Before the Quiz
1. **Do a final 30-minute syntax refresh** the night before
2. **Focus on critical questions** (matplotlib DataFrame plotting, timestamp formats, ChatGPT uses)
3. **Run through common gotchas** (& vs and, merge vs join, deprecated functions)
4. **Get good sleep** - Your 8 years of experience is your biggest asset

### During the Quiz (6 sections, 8-10 minutes each)
1. **Read carefully** - They test exact syntax, not concepts
2. **Trust your experience** - Your first instinct is usually correct
3. **Watch for gotchas** - If something looks "too easy," check for & vs and, etc.
4. **Don't overthink** - These are filter questions, not expert assessments
5. **Eliminate obviously wrong** - Then choose from remaining options
6. **You can't skip between sections** - Each quiz is standalone

### Time Management
- **8 minutes per section** = ~10-12 questions per section
- **<1 minute per question** is the pace
- **Don't get stuck** - If unsure, make best guess and move on
- **This is recall, not problem-solving** - You either know the syntax or you don't

### After Submission
⚠️ **Warning from Glassdoor reviews**: Multiple candidates report **slow or no feedback** after quiz submission. The process can take **weeks**.

**Don't read into silence** - Keep other applications active. Adsquare's hiring process appears to have long lead times.

---

## 🔍 Question Quality Indicators

Each question file includes:
- ✅ **Difficulty rating** (Easy/Medium/Hard)
- ✅ **Estimated time** to answer
- ✅ **Common gotchas** explicitly called out
- ✅ **Working code demonstrations** (not just explanations)
- ✅ **Real data preview** (using mock datasets)

Example question structure:
```python
"""
Question: Boolean Filtering - Multiple Conditions
Difficulty: Easy
Time: 1 minute
"""

# Question presented clearly
# Options A/B/C/D shown
# Data preview displayed
# Solution hidden until ENTER pressed
# Explanation includes common gotchas
# Working code demonstrates the answer
```

---

## 🤝 Contributing

Found a mistake? Want to add more questions? Contributions welcome!

```bash
# To add a new question:
# 1. Copy an existing question file as template
# 2. Follow the established format (see any .py file in questions/)
# 3. Include: question text, options, solution, explanation, gotchas
# 4. Test with: python questions/[topic]/your_new_question.py
# 5. Submit a PR
```

---

## 📝 Notes

### Why This Repository Exists
Real Glassdoor reviews from July 2024 revealed:
- Candidates were **surprised by syntax-heavy questions**
- Quiz tests **exact pandas/matplotlib syntax**, not conceptual knowledge
- **Specific questions** were mentioned (DataFrame plotting, timestamp formats, ChatGPT uses)
- Many candidates felt **under-prepared** despite strong experience

This repository addresses those gaps by providing:
- ✅ Syntax-focused practice questions
- ✅ Questions based on actual review mentions
- ✅ Gotcha identification (& vs and, merge vs join, etc.)
- ✅ Small datasets for quick verification
- ✅ One question per file (focused practice)

### Your Competitive Advantage
- **8 years of production experience** = syntax is muscle memory
- **Led dbt implementation at scale** = deep dbt knowledge
- **Recent hands-on work** = syntax is fresh, not rusty
- **This practice repo** = awareness of common gotchas

**You are well-prepared. This quiz tests "can you code?" not "are you an expert?" - and you clearly can.**

---

## 📞 Support

If you encounter issues with this practice environment:

1. **Setup problems**: Check that Python 3.8+ is installed and venv is activated
2. **Missing dependencies**: Run `pip install -r requirements.txt`
3. **Data loading errors**: Ensure you're running from the repository root directory
4. **Question typos**: Please open an issue with details

---

## 📜 License

This practice repository is for educational purposes. The mock data and questions are fictional and created specifically for quiz preparation.

---

## 🎓 Good Luck!

Remember:
- ✅ Trust your 8 years of experience
- ✅ Watch for common gotchas
- ✅ Read questions carefully
- ✅ Don't overthink - this is a filter, not an expert assessment
- ✅ You've got this! 🚀

**Last Updated**: January 2025 (based on July 2024 Glassdoor reviews)