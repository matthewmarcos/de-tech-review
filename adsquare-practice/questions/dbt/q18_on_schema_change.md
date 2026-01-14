# Question: on_schema_change

**Difficulty:** Medium
**Time:** 2 minutes

---

## Question

You add a new column to an incremental model. What happens on the next `dbt run` with default settings?

### Options

A) The new column is automatically added to the existing table
B) The run fails with a schema mismatch error
C) The new column is ignored; existing table schema unchanged
D) dbt automatically runs a full refresh

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: C**

### Explanation

By default, dbt uses `on_schema_change='ignore'` for incremental models, which means:
- New columns in your SELECT are silently ignored
- The existing table schema remains unchanged
- No errors, no warnings (dangerous!)

### on_schema_change Options:

| Value | Behavior |
|-------|----------|
| `ignore` (default) | Ignore new columns; keep existing schema |
| `fail` | Fail the run if schema differs |
| `append_new_columns` | Add new columns (won't remove/rename) |
| `sync_all_columns` | Full sync: add, remove, change types |

### Configuration:

```sql
{{
  config(
    materialized='incremental',
    unique_key='id',
    on_schema_change='sync_all_columns'  -- Recommended!
  )
}}

SELECT
  id,
  name,
  email,
  phone_number  -- NEW COLUMN: Will be added with sync_all_columns
FROM {{ source('raw', 'users') }}
{% if is_incremental() %}
  WHERE updated_at > (SELECT MAX(updated_at) FROM {{ this }})
{% endif %}
```

### Behavior Comparison:

**Scenario: You add `phone_number` column to model**

```sql
-- Original model
SELECT id, name, email FROM users

-- Updated model
SELECT id, name, email, phone_number FROM users
```

| Setting | Result |
|---------|--------|
| `ignore` | Table still has only: id, name, email |
| `fail` | Error: "Schema mismatch detected" |
| `append_new_columns` | Table now has: id, name, email, phone_number |
| `sync_all_columns` | Table now has: id, name, email, phone_number |

**Scenario: You REMOVE the `email` column**

```sql
-- Original model
SELECT id, name, email FROM users

-- Updated model (email removed)
SELECT id, name, phone_number FROM users
```

| Setting | Result |
|---------|--------|
| `ignore` | Table still has: id, name, email (email keeps old values) |
| `fail` | Error: "Schema mismatch detected" |
| `append_new_columns` | Table has: id, name, email, phone_number (email keeps old values) |
| `sync_all_columns` | Table has: id, name, phone_number (email DROPPED) |

### Full Refresh Override:

When schema changes are too complex, force a full refresh:

```bash
dbt run --select my_model --full-refresh
```

This drops and recreates the table with the new schema.

### Project-level Setting:

```yaml
# dbt_project.yml
models:
  my_project:
    +on_schema_change: sync_all_columns  # Apply to all models
    staging:
      +on_schema_change: fail  # Override for staging
```

### Why other answers are wrong:

- **A)** Only true if `on_schema_change='append_new_columns'` or `sync_all_columns`
- **B)** Only true if `on_schema_change='fail'`
- **D)** dbt never auto-triggers full refresh; you must use `--full-refresh`

### Common Gotcha

**Silent schema drift with `ignore`:**
```sql
-- You think you're selecting phone_number
SELECT id, name, email, phone_number FROM {{ this }}

-- But the table doesn't have phone_number column!
-- You get NULL or an error depending on warehouse
```

**Recommended practice:**
```sql
{{
  config(
    materialized='incremental',
    on_schema_change='fail'  -- At minimum, KNOW when schema drifts
    -- Or: on_schema_change='sync_all_columns' to auto-fix
  )
}}
```

**Data type changes:**
- Only `sync_all_columns` handles data type changes
- Even then, some warehouses may fail on incompatible type changes
- When in doubt: `--full-refresh`
