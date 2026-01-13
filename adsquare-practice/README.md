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
