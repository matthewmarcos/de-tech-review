# Question: ref() vs source()

**Difficulty:** Easy
**Time:** 2 minutes

---

## Question

When do you use `{{ ref() }}` vs `{{ source() }}` in dbt?

### Options

A) `ref()` is for staging models; `source()` is for mart models
B) `ref()` is for dbt models; `source()` is for raw/external tables
C) They are interchangeable; use whichever you prefer
D) `ref()` is deprecated; always use `source()`

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: B**

### Explanation

**`{{ ref('model_name') }}`:**
- References OTHER dbt models
- dbt builds the dependency graph from ref() calls
- Ensures models run in correct order
- Example: `{{ ref('stg_users') }}` references your staging users model

**`{{ source('source_name', 'table_name') }}`:**
- References RAW tables outside of dbt
- Defined in `sources.yml` file
- Allows freshness checks and documentation
- Example: `{{ source('raw_data', 'users') }}` references raw.users table

### Why other answers are wrong:

- **A)** Not about staging vs mart; it's about dbt models vs raw tables
- **C)** NOT interchangeable - completely different purposes
- **D)** ref() is NOT deprecated; it's essential

### Common Gotcha

**Hard-coding table names!**
```sql
-- BAD: Hard-coded table name
SELECT * FROM raw.users

-- GOOD: Using source()
SELECT * FROM {{ source('raw_data', 'users') }}

-- GOOD: Using ref()
SELECT * FROM {{ ref('stg_users') }}
```

### sources.yml example

```yaml
sources:
  - name: raw_data
    database: my_database
    schema: raw
    tables:
      - name: users
      - name: transactions
```
