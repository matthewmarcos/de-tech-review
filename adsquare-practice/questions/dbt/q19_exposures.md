# Question: Exposures

**Difficulty:** Easy
**Time:** 2 minutes

---

## Question

What are dbt exposures used for?

### Options

A) Exposing models as REST APIs
B) Documenting downstream consumers like dashboards and applications
C) Making models public to other dbt projects
D) Exposing raw source data to dbt models

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: B**

### Explanation

**Exposures** document what consumes your dbt models downstream - things like dashboards, applications, ML models, or reports that aren't part of your dbt project.

### Why Use Exposures:

1. **Complete lineage** - See full data flow from source to consumption
2. **Impact analysis** - Know what breaks if you change a model
3. **Ownership** - Document who owns each dashboard/app
4. **Documentation** - Keep everything in one place

### Defining Exposures:

```yaml
# models/exposures.yml
exposures:
  - name: weekly_sales_dashboard
    label: "Weekly Sales Dashboard"
    type: dashboard
    maturity: high
    url: https://bi.company.com/dashboards/123
    description: >
      Executive dashboard showing weekly sales metrics.
      Updated every Monday at 6am.

    depends_on:
      - ref('mart_sales')
      - ref('mart_customers')

    owner:
      name: Analytics Team
      email: analytics@company.com

    tags: ['executive', 'sales']

  - name: customer_churn_model
    type: ml
    maturity: medium
    url: https://mlflow.company.com/models/churn
    description: ML model predicting customer churn probability

    depends_on:
      - ref('fct_customer_activity')
      - ref('dim_customers')

    owner:
      name: Data Science Team
      email: ds@company.com

  - name: customer_api
    type: application
    maturity: high
    url: https://api.company.com/docs
    description: Customer-facing API serving customer data

    depends_on:
      - ref('dim_customers')
      - ref('fct_orders')

    owner:
      name: Backend Team
      email: backend@company.com
```

### Exposure Types:

| Type | Use Case |
|------|----------|
| `dashboard` | BI dashboards (Looker, Tableau, Metabase) |
| `notebook` | Jupyter notebooks, analyses |
| `analysis` | Ad-hoc reports, explorations |
| `ml` | Machine learning models |
| `application` | Applications consuming data |

### Maturity Levels:

| Level | Meaning |
|-------|---------|
| `high` | Production, business-critical |
| `medium` | Important but not critical |
| `low` | Experimental, development |

### Using Exposures in Selection:

```bash
# Run all models that feed the sales dashboard
dbt run --select +exposure:weekly_sales_dashboard

# Test models used by ML model
dbt test --select +exposure:customer_churn_model

# Build everything for an application
dbt build --select +exposure:customer_api
```

### Viewing in dbt Docs:

```bash
dbt docs generate
dbt docs serve
```

Exposures appear in the lineage graph, showing the full path from sources to final consumers.

### Why other answers are wrong:

- **A)** dbt doesn't create APIs; exposures just document consumers
- **C)** That's `access` modifiers in dbt Mesh, not exposures
- **D)** That's what `source()` is for

### Common Gotcha

**Forgetting to update exposures when models change:**
```yaml
depends_on:
  - ref('mart_sales')  # If you rename this model, update here too!
```

**Not using exposures for impact analysis:**
```bash
# Before changing mart_sales, check what depends on it:
dbt ls --select mart_sales+

# This shows all downstream models AND exposures
# You'll see: "exposure:weekly_sales_dashboard" in output
```
