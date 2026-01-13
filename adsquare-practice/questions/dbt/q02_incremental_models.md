# Question: Incremental Models

**Difficulty:** Medium
**Time:** 2 minutes

---

## Question

What is REQUIRED for a properly configured incremental model in dbt?

### Options

A) Just set `materialized='incremental'` in config
B) The `is_incremental()` check AND a unique_key config
C) Use the `--full-refresh` flag on every run
D) Define a `merge_key` in the model config

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: B**

### Explanation

**Required components for incremental models:**

1. **Config block:**
```sql
{{
  config(
    materialized='incremental',
    unique_key='id'  -- Required for proper upserts
  )
}}
```

2. **is_incremental() check:**
```sql
SELECT *
FROM {{ source('raw', 'events') }}
{% if is_incremental() %}
  WHERE event_date > (SELECT MAX(event_date) FROM {{ this }})
{% endif %}
```

**Why is_incremental() is needed:**
- On FIRST run: Load all data (is_incremental() returns False)
- On SUBSEQUENT runs: Only load new data (is_incremental() returns True)
- Without this check, you'd either always load everything or miss initial load

**Why unique_key is needed:**
- Enables MERGE/UPSERT behavior instead of just INSERT
- Without it, you get duplicates when the same row is processed again

### Why other answers are wrong:

- **A)** Missing is_incremental() check and unique_key
- **C)** --full-refresh defeats the purpose (reloads everything)
- **D)** The parameter is `unique_key`, not `merge_key`

### Common Gotcha

Forgetting `is_incremental()` check:
- First run would fail trying to query non-existent table
- Or: Always loading full data, never being truly incremental
