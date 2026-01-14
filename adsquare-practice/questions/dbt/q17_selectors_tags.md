# Question: Selectors and Tags

**Difficulty:** Medium
**Time:** 2 minutes

---

## Question

What does `dbt run --select +orders+` do?

### Options

A) Runs only the `orders` model
B) Runs `orders` and ALL its upstream AND downstream models
C) Runs `orders` and only its direct parents and children
D) Syntax error - plus signs are not valid

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: B**

### Explanation

**Node selection syntax** allows you to run specific subsets of your project.

### Selection Operators:

| Syntax | Meaning |
|--------|---------|
| `model_name` | Just that model |
| `+model_name` | Model AND all upstream (parents) |
| `model_name+` | Model AND all downstream (children) |
| `+model_name+` | Model AND all upstream AND downstream |
| `model_name+1` | Model AND 1 level downstream |
| `2+model_name` | Model AND 2 levels upstream |
| `@model_name` | Model AND all upstream, plus downstream of upstream |

### Examples:

```bash
# Just the orders model
dbt run --select orders

# orders + all its ancestors (staging, sources referenced)
dbt run --select +orders

# orders + all its descendants (marts that use orders)
dbt run --select orders+

# Full lineage - everything connected to orders
dbt run --select +orders+

# orders + only 1 downstream level
dbt run --select orders+1

# orders + 2 upstream levels
dbt run --select 2+orders
```

### Tags:

```sql
-- In model file
{{ config(tags=['daily', 'marketing']) }}

SELECT * FROM {{ ref('stg_users') }}
```

```yaml
# Or in dbt_project.yml
models:
  my_project:
    marketing:
      +tags: ['marketing', 'daily']
```

```bash
# Run all models with 'daily' tag
dbt run --select tag:daily

# Run models with 'marketing' tag
dbt run --select tag:marketing

# Combine with operators
dbt run --select tag:daily+  # Daily models and their children
```

### Other Selectors:

```bash
# By path/folder
dbt run --select models/staging/
dbt run --select staging.*  # Wildcard

# By materialization
dbt run --select config.materialized:incremental

# By source
dbt run --select source:raw_data+  # All models using this source

# By package
dbt run --select package:dbt_utils

# Exclude models
dbt run --select +orders --exclude stg_users

# Multiple selections (union)
dbt run --select orders customers payments

# Intersection
dbt run --select +orders,tag:daily  # Upstream of orders AND tagged daily
```

### State-based Selection:

```bash
# Only modified models (requires manifest comparison)
dbt run --select state:modified --state ./prod-manifest

# New models
dbt run --select state:new

# Modified + downstream
dbt run --select state:modified+
```

### YAML Selectors (reusable):

```yaml
# selectors.yml
selectors:
  - name: daily_run
    definition:
      union:
        - tag: daily
        - '+orders'
    default: true  # Use when no --select specified

  - name: ci_run
    definition:
      method: state
      value: modified
      children: true
```

```bash
# Use named selector
dbt run --selector daily_run
```

### Why other answers are wrong:

- **A)** That would be just `dbt run --select orders` (no plus signs)
- **C)** Plus signs mean ALL levels, not just direct; use `1+model+1` for direct only
- **D)** Plus signs are valid and commonly used

### Common Gotcha

**Forgetting quotes in complex selectors:**
```bash
# WRONG: Shell interprets + as special character
dbt run --select +orders+

# SAFER: Quote the selector
dbt run --select "+orders+"
```

**Intersection vs Union:**
```bash
# UNION (runs both): space-separated
dbt run --select orders customers  # Runs orders AND customers

# INTERSECTION: comma-separated
dbt run --select +orders,tag:daily  # Runs models that are BOTH upstream of orders AND tagged daily
```
