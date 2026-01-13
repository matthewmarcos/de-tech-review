# Question: dbt Materializations

**Difficulty:** Easy
**Time:** 2 minutes

---

## Question

What are the four built-in dbt materialization types?

### Options

A) table, view, snapshot, seed
B) table, view, incremental, ephemeral
C) table, view, materialized_view, incremental
D) source, staging, intermediate, mart

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: B**

### Explanation

**The 4 built-in materializations:**

1. **table**
   - Creates a physical table
   - Drops and recreates on each run
   - Good for: final models, frequently queried data

2. **view**
   - Creates a database view
   - No data storage (query runs on access)
   - Good for: simple transformations, rarely queried models

3. **incremental**
   - Appends/merges new data to existing table
   - Only processes new/changed data
   - Good for: large fact tables, event data

4. **ephemeral**
   - NOT materialized in database
   - Inlined as CTE in downstream models
   - Good for: intermediate logic, reducing warehouse objects

### Configuration:

```sql
-- In model file
{{ config(materialized='incremental') }}

-- Or in dbt_project.yml
models:
  my_project:
    staging:
      +materialized: view
    marts:
      +materialized: table
```

### Why other answers are wrong:

- **A)** snapshot and seed are dbt features, not materializations
- **C)** materialized_view is NOT a built-in (though some adapters support it)
- **D)** These are naming conventions/layers, not materializations

### Common Gotcha

Confusing materializations with project structure!
- source/staging/intermediate/mart = naming conventions
- table/view/incremental/ephemeral = how data is stored
