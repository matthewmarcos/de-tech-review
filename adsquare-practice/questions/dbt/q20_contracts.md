# Question: Model Contracts

**Difficulty:** Medium
**Time:** 2 minutes

---

## Question

What happens when you enable `contract: enforced: true` on a dbt model?

### Options

A) The model becomes read-only and cannot be modified
B) dbt validates that the model output matches the defined column schema
C) Downstream models are blocked from using this model
D) The model is automatically tested on every run

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: B**

### Explanation

**Model contracts** (introduced in dbt v1.5) enforce that a model's output matches a predefined schema. This ensures:
- Column names are correct
- Data types match expectations
- Required columns exist

### Enabling Contracts:

```yaml
# models/schema.yml
models:
  - name: dim_customers
    config:
      contract:
        enforced: true
    columns:
      - name: customer_id
        data_type: int
      - name: customer_name
        data_type: varchar(100)
      - name: email
        data_type: varchar(255)
      - name: created_at
        data_type: timestamp
```

### What Contracts Validate:

| Check | Description |
|-------|-------------|
| Column names | All defined columns must exist |
| Column order | Columns must be in specified order |
| Data types | Types must match exactly |

### Example Failure:

```yaml
# schema.yml expects:
columns:
  - name: customer_id
    data_type: int
```

```sql
-- Model returns:
SELECT
  customer_id::varchar AS customer_id  -- WRONG TYPE!
FROM ...
```

**Error:** `Contract violation: customer_id expected type 'int' but got 'varchar'`

### Adding Constraints:

```yaml
models:
  - name: dim_customers
    config:
      contract:
        enforced: true
    columns:
      - name: customer_id
        data_type: int
        constraints:
          - type: not_null
          - type: primary_key
      - name: email
        data_type: varchar(255)
        constraints:
          - type: not_null
      - name: status
        data_type: varchar(20)
        constraints:
          - type: check
            expression: "status IN ('active', 'inactive', 'pending')"
```

### Constraint Types:

| Type | Description | Warehouse Support |
|------|-------------|-------------------|
| `not_null` | Column cannot be NULL | All |
| `unique` | No duplicate values | All |
| `primary_key` | Unique + Not Null | All |
| `foreign_key` | References another table | Some |
| `check` | Custom expression | Some |

### Data Type Aliases:

```yaml
columns:
  - name: id
    data_type: int  # Or: integer, int4, bigint, etc.
  - name: amount
    data_type: numeric(10,2)  # Precision and scale
  - name: name
    data_type: varchar(100)  # Or: text, string
  - name: is_active
    data_type: boolean
  - name: created_at
    data_type: timestamp  # Or: timestamp_ntz, datetime
```

### Project-level Contracts:

```yaml
# dbt_project.yml
models:
  my_project:
    marts:
      +contract:
        enforced: true  # All mart models require contracts
```

### Combining with Access Modifiers (dbt Mesh):

```yaml
models:
  - name: dim_customers
    access: public  # Exposed to other projects
    config:
      contract:
        enforced: true  # Required for public models!
```

### Why other answers are wrong:

- **A)** Contracts don't make models read-only; they validate output
- **C)** Contracts don't block usage; they ensure schema compliance
- **D)** Contracts are schema validation, not data tests; tests still run separately

### Common Gotcha

**Data type mismatches across warehouses:**
```yaml
# This might fail on some warehouses:
data_type: int

# Be explicit for cross-warehouse compatibility:
data_type: integer  # or bigint, int64, etc.
```

**Forgetting column order matters:**
```yaml
# Contract expects: id, name, email
columns:
  - name: id
  - name: name
  - name: email
```

```sql
-- WRONG: Different order breaks contract!
SELECT name, id, email FROM ...

-- CORRECT: Match the order
SELECT id, name, email FROM ...
```

**When to use contracts:**
- Public/shared models (dbt Mesh)
- Critical business models
- Models consumed by external systems
- API-like interfaces between teams
