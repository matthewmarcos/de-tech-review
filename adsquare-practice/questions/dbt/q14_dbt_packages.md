# Question: dbt Packages

**Difficulty:** Easy
**Time:** 2 minutes

---

## Question

How do you install and use external dbt packages like `dbt_utils`?

### Options

A) Run `pip install dbt-utils` and import in models
B) Define in `packages.yml` and run `dbt deps`
C) Add to `dbt_project.yml` under `dependencies`
D) Download manually and place in `packages/` folder

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: B**

### Explanation

**dbt packages** are reusable collections of models, macros, and tests that can be shared across projects.

### Installing Packages:

**Step 1:** Create `packages.yml` in project root:

```yaml
# packages.yml
packages:
  - package: dbt-labs/dbt_utils
    version: 1.1.1

  - package: calogica/dbt_expectations
    version: 0.10.1

  - package: dbt-labs/codegen
    version: 0.12.1

  # Git packages (for internal/custom packages)
  - git: "https://github.com/your-org/your-dbt-package.git"
    revision: v1.0.0

  # Local packages
  - local: ../shared-dbt-package
```

**Step 2:** Install packages:

```bash
dbt deps
```

This downloads packages to `dbt_packages/` folder (gitignored by default).

### Popular Packages:

| Package | Purpose |
|---------|---------|
| `dbt_utils` | Utility macros (surrogate keys, pivots, etc.) |
| `dbt_expectations` | Great Expectations-style tests |
| `codegen` | Generate YAML and SQL automatically |
| `dbt_date` | Date dimension and utilities |
| `dbt_audit_helper` | Compare model outputs |

### Using dbt_utils:

```sql
-- Generate surrogate key
SELECT
  {{ dbt_utils.generate_surrogate_key(['user_id', 'order_id']) }} AS sk,
  *
FROM {{ ref('orders') }}

-- Get all columns except specific ones
SELECT
  {{ dbt_utils.star(from=ref('users'), except=['password', 'ssn']) }}
FROM {{ ref('users') }}

-- Pivot data
{{ dbt_utils.pivot(
    column='status',
    values=['pending', 'completed', 'failed'],
    agg='count',
    then_value=1
) }}

-- Union multiple relations
{{ dbt_utils.union_relations(
    relations=[ref('orders_2022'), ref('orders_2023'), ref('orders_2024')]
) }}
```

### Using dbt_expectations (testing):

```yaml
# schema.yml
models:
  - name: orders
    columns:
      - name: amount
        tests:
          - dbt_expectations.expect_column_values_to_be_between:
              min_value: 0
              max_value: 10000
      - name: email
        tests:
          - dbt_expectations.expect_column_values_to_match_regex:
              regex: "^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\\.[a-zA-Z0-9-.]+$"
```

### Why other answers are wrong:

- **A)** dbt packages are NOT Python packages; don't use pip
- **C)** `dbt_project.yml` is for project config, not package dependencies
- **D)** Manual download works but `dbt deps` is the standard approach

### Common Gotcha

**Forgetting to run `dbt deps`:**
```bash
# After updating packages.yml, always run:
dbt deps

# Then your models can use the package macros
```

**Version pinning:**
```yaml
# BAD: No version specified (may break on updates)
packages:
  - package: dbt-labs/dbt_utils

# GOOD: Pin to specific version
packages:
  - package: dbt-labs/dbt_utils
    version: 1.1.1

# GOOD: Version range
packages:
  - package: dbt-labs/dbt_utils
    version: [">=1.0.0", "<2.0.0"]
```
