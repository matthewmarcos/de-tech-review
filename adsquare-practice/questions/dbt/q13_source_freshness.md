# Question: Source Freshness

**Difficulty:** Easy
**Time:** 2 minutes

---

## Question

What is required to run `dbt source freshness` on a source table?

### Options

A) Just define the source in `sources.yml`
B) Configure `freshness` thresholds AND `loaded_at_field`
C) Set `materialized='freshness'` in the model config
D) Run `dbt run` first, then `dbt source freshness`

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: B**

### Explanation

**Source freshness** allows you to monitor how current your source data is. dbt checks when data was last loaded and alerts if it's stale.

### Required Configuration:

```yaml
# models/staging/sources.yml
sources:
  - name: raw_data
    database: my_database
    schema: raw

    # Option 1: Set freshness at source level (applies to all tables)
    freshness:
      warn_after: {count: 12, period: hour}
      error_after: {count: 24, period: hour}
    loaded_at_field: _etl_loaded_at  # Column with load timestamp

    tables:
      - name: users
      - name: orders
        # Option 2: Override freshness per table
        freshness:
          warn_after: {count: 6, period: hour}
          error_after: {count: 12, period: hour}
        loaded_at_field: updated_at  # Different column for this table
      - name: audit_logs
        freshness: null  # Disable freshness check for this table
```

### Running Freshness Checks:

```bash
# Check all sources with freshness configured
dbt source freshness

# Check specific source
dbt source freshness --select source:raw_data

# Check specific table
dbt source freshness --select source:raw_data.orders
```

### Output Example:

```
Running freshness check on source raw_data.users
  max(loaded_at) = 2024-01-15 10:30:00
  Current time = 2024-01-15 14:30:00
  Age = 4 hours
  Status: PASS (warn_after: 12 hours)

Running freshness check on source raw_data.orders
  max(loaded_at) = 2024-01-14 08:00:00
  Current time = 2024-01-15 14:30:00
  Age = 30.5 hours
  Status: ERROR (error_after: 24 hours)
```

### Freshness Filter (Optimize Performance):

```yaml
sources:
  - name: raw_data
    freshness:
      warn_after: {count: 12, period: hour}
      error_after: {count: 24, period: hour}
      # Only check recent data (performance optimization)
      filter: _etl_loaded_at > dateadd(day, -3, current_timestamp)
    loaded_at_field: _etl_loaded_at
    tables:
      - name: large_events_table
```

### Why other answers are wrong:

- **A)** Just defining source isn't enough; need freshness thresholds and loaded_at_field
- **C)** `freshness` is not a materialization; it's a source property
- **D)** `dbt source freshness` runs independently; no need to run models first

### Common Gotcha

**Forgetting `loaded_at_field`:**
```yaml
# WRONG: freshness without loaded_at_field
sources:
  - name: raw_data
    freshness:
      warn_after: {count: 12, period: hour}
    tables:
      - name: users  # This will fail!

# CORRECT: Include loaded_at_field
sources:
  - name: raw_data
    freshness:
      warn_after: {count: 12, period: hour}
    loaded_at_field: _etl_loaded_at  # Required!
    tables:
      - name: users
```

**Using in CI/CD:**
```bash
# Fail the pipeline if sources are stale
dbt source freshness --select source:raw_data
# Exit code 1 if any source exceeds error_after threshold
```
