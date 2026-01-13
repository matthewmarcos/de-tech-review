# Question: dbt Seeds

**Difficulty:** Easy
**Time:** 2 minutes

---

## Question

When should you use dbt seeds?

### Options

A) For loading large production datasets
B) For small, static CSV lookup tables
C) For seeding test data in CI/CD
D) For initial database schema creation

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: B**

### Explanation

**dbt Seeds:**
- Load small CSV files into your data warehouse
- Stored in `seeds/` directory
- Version controlled with your dbt project
- Run with `dbt seed`

### Good use cases:

```
seeds/
├── country_codes.csv      # ISO country mappings
├── status_definitions.csv # Status code lookups
└── team_mappings.csv      # Department/team hierarchies
```

### Example seed file:

```csv
# seeds/country_codes.csv
country_code,country_name,region
US,United States,North America
DE,Germany,Europe
UK,United Kingdom,Europe
```

### Reference in models:

```sql
SELECT
    u.*,
    c.country_name
FROM {{ ref('users') }} u
LEFT JOIN {{ ref('country_codes') }} c
    ON u.country_code = c.country_code
```

### Seed configuration:

```yaml
# dbt_project.yml
seeds:
  my_project:
    country_codes:
      +column_types:
        country_code: varchar(2)
```

### Why other answers are wrong:

- **A)** Seeds are for SMALL data; use proper ETL for large datasets
- **C)** Seeds aren't specifically for testing (though can be used)
- **D)** dbt doesn't manage schema creation this way

### Guidelines:

| Seed Size | Recommendation |
|-----------|----------------|
| < 1000 rows | ✅ Good for seeds |
| 1000-10000 rows | ⚠️ Consider alternatives |
| > 10000 rows | ❌ Use proper data loading |

### Common Gotcha

Using seeds for large data! Seeds are meant for small, rarely-changing lookup data.
