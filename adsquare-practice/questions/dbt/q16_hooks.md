# Question: Pre and Post Hooks

**Difficulty:** Easy
**Time:** 2 minutes

---

## Question

When does a `post_hook` execute in dbt?

### Options

A) After `dbt run` completes for ALL models
B) After EACH model is built successfully
C) After the dbt project is compiled
D) After tests pass on the model

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: B**

### Explanation

**Hooks** are SQL statements that run before or after a model is built.

| Hook Type | When it Runs |
|-----------|-------------|
| `pre_hook` | BEFORE the model's CREATE/INSERT statement |
| `post_hook` | AFTER the model is successfully built |

### Model-level hooks:

```sql
{{
  config(
    materialized='table',
    post_hook=[
      "GRANT SELECT ON {{ this }} TO ROLE analysts",
      "GRANT SELECT ON {{ this }} TO ROLE data_scientists",
      "ANALYZE TABLE {{ this }}"
    ]
  )
}}

SELECT *
FROM {{ ref('stg_users') }}
```

### Using pre_hook:

```sql
{{
  config(
    materialized='incremental',
    pre_hook="DELETE FROM {{ this }} WHERE created_at < DATEADD(day, -90, CURRENT_DATE)"
  )
}}

SELECT *
FROM {{ source('raw', 'events') }}
{% if is_incremental() %}
  WHERE created_at > (SELECT MAX(created_at) FROM {{ this }})
{% endif %}
```

### Project-level hooks (dbt_project.yml):

```yaml
# dbt_project.yml
models:
  my_project:
    marts:
      +post_hook:
        - "GRANT SELECT ON {{ this }} TO ROLE analysts"
    staging:
      +pre_hook:
        - "{{ log('Building: ' ~ this, info=True) }}"
```

### on-run-start and on-run-end:

These run once per `dbt run` invocation:

```yaml
# dbt_project.yml
on-run-start:
  - "{{ log('Starting dbt run...', info=True) }}"
  - "CREATE SCHEMA IF NOT EXISTS {{ target.schema }}_staging"

on-run-end:
  - "{{ log('dbt run complete!', info=True) }}"
  - "GRANT USAGE ON SCHEMA {{ target.schema }} TO ROLE analysts"
```

### Common Hook Use Cases:

```sql
-- Grant permissions
post_hook="GRANT SELECT ON {{ this }} TO analysts"

-- Analyze/optimize table
post_hook="ANALYZE TABLE {{ this }}"

-- Add comments/descriptions
post_hook="COMMENT ON TABLE {{ this }} IS 'User dimension table'"

-- Clean up before rebuild
pre_hook="TRUNCATE TABLE {{ this }}"

-- Audit logging
post_hook="INSERT INTO audit_log VALUES ('{{ this }}', CURRENT_TIMESTAMP)"
```

### Transaction behavior:

```sql
{{
  config(
    post_hook={
      "sql": "GRANT SELECT ON {{ this }} TO analysts",
      "transaction": true  -- Run inside the model's transaction (default)
    }
  )
}}

-- Or run outside transaction:
{{
  config(
    post_hook={
      "sql": "VACUUM {{ this }}",
      "transaction": false  -- Run after transaction commits
    }
  )
}}
```

### Why other answers are wrong:

- **A)** That's `on-run-end`, not `post_hook`
- **C)** Hooks run during execution, not compilation
- **D)** Hooks run regardless of tests; tests run separately with `dbt test`

### Common Gotcha

**Hook order matters:**
```sql
{{
  config(
    post_hook=[
      "GRANT SELECT ON {{ this }} TO role1",  -- Runs first
      "GRANT SELECT ON {{ this }} TO role2"   -- Runs second
    ]
  )
}}
```

**Hooks fail silently on some warehouses:**
- If a GRANT fails due to permissions, the model may still succeed
- Check your warehouse logs for hook failures
