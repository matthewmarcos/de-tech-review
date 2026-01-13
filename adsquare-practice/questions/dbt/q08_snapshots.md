# Question: dbt Snapshots

**Difficulty:** Medium
**Time:** 2 minutes

---

## Question

What are dbt snapshots used for?

### Options

A) Creating backups of your models
B) Tracking slowly changing dimensions (SCD Type 2)
C) Taking point-in-time exports of data
D) Versioning your dbt project code

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: B**

### Explanation

**dbt Snapshots:**
- Track how data CHANGES over time
- Implement SCD Type 2 (Slowly Changing Dimensions)
- Add validity columns: `dbt_valid_from`, `dbt_valid_to`
- Keep history of all record states

### Example snapshot:

```sql
-- snapshots/user_snapshot.sql
{% snapshot users_snapshot %}

{{
    config(
      target_schema='snapshots',
      unique_key='user_id',
      strategy='timestamp',
      updated_at='updated_at',
    )
}}

SELECT * FROM {{ source('raw', 'users') }}

{% endsnapshot %}
```

### Strategies:

1. **timestamp** - Uses an `updated_at` column
   - Detects changes when timestamp changes

2. **check** - Compares specific columns
   - Detects changes when column values differ
   ```sql
   strategy='check',
   check_cols=['status', 'email']
   ```

### Resulting columns:

| Column | Description |
|--------|-------------|
| `dbt_scd_id` | Surrogate key for snapshot record |
| `dbt_updated_at` | When snapshot detected the change |
| `dbt_valid_from` | When this version became valid |
| `dbt_valid_to` | When this version was replaced (NULL = current) |

### Why other answers are wrong:

- **A)** Not for backups; for tracking changes
- **C)** Not exports; stored in warehouse with history
- **D)** Use Git for code versioning

### Common Gotcha

Confusing snapshots with regular incremental models!
- Incremental: Append new records
- Snapshot: Track changes to existing records
