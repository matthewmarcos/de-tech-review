# Question: dbt Project Structure

**Difficulty:** Easy
**Time:** 2 minutes

---

## Question

What goes in the `models/`, `macros/`, and `tests/` directories?

### Options

A) models/ = Python scripts, macros/ = SQL templates, tests/ = pytest files
B) models/ = SQL transformations, macros/ = reusable SQL, tests/ = custom test queries
C) models/ = YAML configs, macros/ = Jinja templates, tests/ = unit tests
D) All three are interchangeable for organizing SQL

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: B**

### Explanation

**Standard dbt project structure:**

```
my_dbt_project/
├── dbt_project.yml          # Project configuration
├── models/                  # SQL transformations (your models)
│   ├── staging/
│   │   └── stg_users.sql
│   ├── intermediate/
│   │   └── int_user_orders.sql
│   └── marts/
│       └── dim_users.sql
├── macros/                  # Reusable SQL/Jinja code
│   ├── generate_schema_name.sql
│   └── cents_to_dollars.sql
├── tests/                   # Custom singular tests
│   └── assert_positive_amounts.sql
├── seeds/                   # CSV files to load
│   └── country_codes.csv
├── snapshots/               # SCD Type 2 snapshots
│   └── users_snapshot.sql
└── analyses/                # Ad-hoc queries (not materialized)
    └── weekly_report.sql
```

### Directory purposes:

| Directory | Contains | Runs With |
|-----------|----------|-----------|
| `models/` | SQL SELECT statements | `dbt run` |
| `macros/` | Reusable Jinja/SQL functions | Called from models |
| `tests/` | Singular test queries | `dbt test` |
| `seeds/` | CSV files | `dbt seed` |
| `snapshots/` | SCD tracking queries | `dbt snapshot` |
| `analyses/` | Ad-hoc SQL (not built) | `dbt compile` |

### Why other answers are wrong:

- **A)** dbt uses SQL/Jinja, not Python; tests aren't pytest
- **C)** YAML is for configs (schema.yml), not in models/
- **D)** Each directory has a specific purpose

### Common Gotcha

Putting custom tests in wrong location!
- **Singular tests** → `tests/` folder (full SQL queries)
- **Generic tests** → `macros/` folder (reusable test macros)
- **Schema tests** → `schema.yml` files (using built-in tests)
