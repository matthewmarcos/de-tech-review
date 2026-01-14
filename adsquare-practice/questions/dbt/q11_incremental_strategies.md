# Question: Incremental Strategies

**Difficulty:** Medium
**Time:** 2 minutes

---

## Question

Which incremental strategy should you use when you need to UPDATE existing rows based on a unique key?

### Options

A) `append` - just insert new rows
B) `delete+insert` - delete matching rows, then insert
C) `merge` - upsert rows using unique_key
D) `insert_overwrite` - replace entire partitions

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: C**

### Explanation

**dbt incremental strategies:**

| Strategy | Behavior | Best For |
|----------|----------|----------|
| `append` | INSERT only, no updates | Event logs, immutable data |
| `delete+insert` | DELETE matching rows, then INSERT | Full row replacement |
| `merge` | UPSERT (INSERT or UPDATE) | Most common, updating rows |
| `insert_overwrite` | Replace entire partitions | Partitioned tables (BigQuery/Spark) |

### Configuration:

```sql
{{
  config(
    materialized='incremental',
    unique_key='id',
    incremental_strategy='merge'  -- Default for most warehouses
  )
}}

SELECT *
FROM {{ source('raw', 'users') }}
{% if is_incremental() %}
  WHERE updated_at > (SELECT MAX(updated_at) FROM {{ this }})
{% endif %}
```

### Strategy Details:

**1. append:**
```sql
{{ config(
    materialized='incremental',
    incremental_strategy='append'
) }}
-- No unique_key needed; just INSERTs new rows
-- WARNING: Can create duplicates if same data processed twice!
```

**2. delete+insert:**
```sql
{{ config(
    materialized='incremental',
    unique_key='id',
    incremental_strategy='delete+insert'
) }}
-- Deletes ALL rows matching unique_key, then inserts
-- Good when entire row needs replacement
```

**3. merge (default):**
```sql
{{ config(
    materialized='incremental',
    unique_key='id',
    incremental_strategy='merge'
) }}
-- Updates existing rows, inserts new ones
-- Most efficient for typical update patterns
```

**4. insert_overwrite (BigQuery/Spark/Databricks):**
```sql
{{ config(
    materialized='incremental',
    incremental_strategy='insert_overwrite',
    partition_by={'field': 'event_date', 'data_type': 'date'}
) }}
-- Replaces entire partitions
-- Very efficient for partitioned data
```

### Why other answers are wrong:

- **A)** `append` only inserts, never updates existing rows
- **B)** `delete+insert` works but is less efficient than merge for updates
- **D)** `insert_overwrite` is for partition replacement, not row-level updates

### Common Gotcha

Using `append` when you need updates:
```sql
-- With append strategy, running twice on same data = duplicates!
-- Use merge or delete+insert when rows can be processed multiple times
```

**Warehouse-specific defaults:**
- Snowflake, BigQuery, Redshift: `merge`
- Spark/Databricks: `append`
- PostgreSQL: `delete+insert`
