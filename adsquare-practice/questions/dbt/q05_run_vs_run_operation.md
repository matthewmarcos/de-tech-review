# Question: dbt run vs run-operation

**Difficulty:** Medium
**Time:** 2 minutes

---

## Question

When should you use `dbt run` vs `dbt run-operation`?

### Options

A) `run` for development, `run-operation` for production
B) `run` for models, `run-operation` for macros with side effects
C) They are interchangeable commands
D) `run-operation` is deprecated; use `run` with `--macro` flag

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: B**

### Explanation

**`dbt run`:**
- Executes dbt MODELS
- Builds tables/views in your data warehouse
- Follows the DAG (dependency graph)
- Example: `dbt run --select my_model`

**`dbt run-operation`:**
- Executes a specific MACRO
- For procedural operations that aren't model-based
- Doesn't create models
- Example: `dbt run-operation my_macro --args '{"param": "value"}'`

### Use cases for run-operation:

```sql
-- macros/grant_permissions.sql
{% macro grant_permissions(role) %}
    {% set sql %}
        GRANT SELECT ON ALL TABLES IN SCHEMA {{ target.schema }} TO {{ role }};
    {% endset %}

    {% do run_query(sql) %}
    {{ log("Granted permissions to " ~ role, info=True) }}
{% endmacro %}
```

```bash
# Execute the macro
dbt run-operation grant_permissions --args '{"role": "analysts"}'
```

### Common run-operation uses:

- Granting permissions
- Creating schemas
- Dropping old tables
- One-time data fixes
- Administrative tasks

### Why other answers are wrong:

- **A)** Both work in dev and prod
- **C)** Very different purposes
- **D)** run-operation is NOT deprecated

### Common Gotcha

Trying to use `dbt run` to execute a standalone macro!
Models produce data artifacts; macros with `run-operation` are for side effects.
