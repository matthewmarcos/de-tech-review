# Question: Snapshot Strategies

**Difficulty:** Medium
**Time:** 2 minutes

---

## Question

Which snapshot strategy should you use when your source table does NOT have an `updated_at` timestamp column?

### Options

A) `timestamp` strategy with a default value
B) `check` strategy with specific columns to monitor
C) `scd` strategy with type parameter
D) `incremental` strategy with unique_key

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: B**

### Explanation

**dbt snapshot strategies:**

| Strategy | How it detects changes | Requires |
|----------|----------------------|----------|
| `timestamp` | Compares `updated_at` column | `updated_at` column in source |
| `check` | Compares specified column values | Columns to monitor |

### timestamp strategy:

```sql
{% snapshot users_snapshot %}
{{
  config(
    target_schema='snapshots',
    unique_key='user_id',
    strategy='timestamp',
    updated_at='updated_at'  -- Required column
  )
}}
SELECT * FROM {{ source('raw', 'users') }}
{% endsnapshot %}
```

### check strategy:

```sql
{% snapshot users_snapshot %}
{{
  config(
    target_schema='snapshots',
    unique_key='user_id',
    strategy='check',
    check_cols=['status', 'email', 'name']  -- Monitor these columns
    -- Or use: check_cols='all' to monitor ALL columns
  )
}}
SELECT * FROM {{ source('raw', 'users') }}
{% endsnapshot %}
```

### Handling Hard Deletes:

By default, snapshots don't track deleted records. Enable with:

```sql
{% snapshot users_snapshot %}
{{
  config(
    target_schema='snapshots',
    unique_key='user_id',
    strategy='timestamp',
    updated_at='updated_at',
    invalidate_hard_deletes=true  -- Track deletions!
  )
}}
SELECT * FROM {{ source('raw', 'users') }}
{% endsnapshot %}
```

When `invalidate_hard_deletes=true`:
- Records deleted from source get `dbt_valid_to` set to current timestamp
- You can identify deleted records in snapshot table

### Snapshot Output Columns:

| Column | Description |
|--------|-------------|
| `dbt_scd_id` | Unique surrogate key for each snapshot row |
| `dbt_updated_at` | When dbt detected the change |
| `dbt_valid_from` | When this version became active |
| `dbt_valid_to` | When this version was superseded (NULL = current) |

### Querying Current Records:

```sql
-- Get current state of all records
SELECT *
FROM {{ ref('users_snapshot') }}
WHERE dbt_valid_to IS NULL
```

### Why other answers are wrong:

- **A)** `timestamp` requires an actual `updated_at` column; no default value option
- **C)** `scd` is not a strategy name; dbt snapshots implement SCD Type 2 automatically
- **D)** `incremental` is a materialization, not a snapshot strategy

### Common Gotcha

**Using `check_cols='all'` on large tables:**
```sql
-- This compares EVERY column on EVERY row - very expensive!
check_cols='all'

-- Better: specify only columns that indicate meaningful changes
check_cols=['status', 'email', 'address']
```

**Forgetting `invalidate_hard_deletes`:**
- Without it, deleted records stay as "current" forever
- Their `dbt_valid_to` remains NULL even after deletion from source
