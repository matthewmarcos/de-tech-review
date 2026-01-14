# Question: Advanced Jinja Patterns

**Difficulty:** Medium
**Time:** 3 minutes

---

## Question

What does this Jinja code produce?

```sql
{% set payment_methods = ['credit_card', 'cash', 'bank_transfer'] %}
SELECT
  order_id,
  {% for method in payment_methods %}
    SUM(CASE WHEN payment_method = '{{ method }}' THEN amount ELSE 0 END) AS {{ method }}_total
    {% if not loop.last %},{% endif %}
  {% endfor %}
FROM orders
GROUP BY order_id
```

### Options

A) Syntax error - loops cannot be used in SELECT
B) Three SUM columns with trailing comma issue
C) Three SUM columns, properly comma-separated
D) A single column with concatenated method names

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: C**

### Explanation

The Jinja code **compiles** to:

```sql
SELECT
  order_id,
  SUM(CASE WHEN payment_method = 'credit_card' THEN amount ELSE 0 END) AS credit_card_total,
  SUM(CASE WHEN payment_method = 'cash' THEN amount ELSE 0 END) AS cash_total,
  SUM(CASE WHEN payment_method = 'bank_transfer' THEN amount ELSE 0 END) AS bank_transfer_total
FROM orders
GROUP BY order_id
```

### Key Jinja Patterns:

**1. Setting variables:**
```sql
{% set my_list = ['a', 'b', 'c'] %}
{% set my_dict = {'key': 'value'} %}
{% set my_var = 'hello' %}
```

**2. Loops with `loop` object:**
```sql
{% for item in items %}
  {{ item }}
  {{ loop.index }}      -- 1-based index (1, 2, 3...)
  {{ loop.index0 }}     -- 0-based index (0, 1, 2...)
  {{ loop.first }}      -- True on first iteration
  {{ loop.last }}       -- True on last iteration
  {{ loop.length }}     -- Total number of items
{% endfor %}
```

**3. Conditionals:**
```sql
{% if target.name == 'prod' %}
  SELECT * FROM prod_table
{% elif target.name == 'dev' %}
  SELECT * FROM dev_table LIMIT 1000
{% else %}
  SELECT * FROM test_table
{% endif %}
```

**4. Filters (transform values):**
```sql
{{ 'hello' | upper }}           -- HELLO
{{ 'HELLO' | lower }}           -- hello
{{ my_list | join(', ') }}      -- a, b, c
{{ '  trim me  ' | trim }}      -- trim me
{{ variable | default('N/A') }} -- Use default if undefined
```

**5. The `this` keyword:**
```sql
{% if is_incremental() %}
  WHERE updated_at > (SELECT MAX(updated_at) FROM {{ this }})
{% endif %}
-- {{ this }} = the current model's table reference
```

**6. run_query for dynamic SQL:**
```sql
{% set results = run_query("SELECT DISTINCT status FROM " ~ ref('orders')) %}
{% set statuses = results.columns[0].values() %}

SELECT
  {% for status in statuses %}
    SUM(CASE WHEN status = '{{ status }}' THEN 1 ELSE 0 END) AS {{ status }}_count
    {% if not loop.last %},{% endif %}
  {% endfor %}
FROM {{ ref('orders') }}
```

**7. adapter object (cross-database compatibility):**
```sql
{% if adapter.type() == 'bigquery' %}
  PARSE_DATE('%Y%m%d', date_string)
{% elif adapter.type() == 'snowflake' %}
  TO_DATE(date_string, 'YYYYMMDD')
{% elif adapter.type() == 'postgres' %}
  TO_DATE(date_string, 'YYYYMMDD')
{% endif %}
```

**8. Whitespace control:**
```sql
-- Hyphens remove whitespace
{%- set x = 'value' -%}
{{- x -}}
```

### Why other answers are wrong:

- **A)** Loops work perfectly in SQL with Jinja
- **B)** `{% if not loop.last %}` correctly handles trailing commas
- **D)** Loop generates multiple columns, not concatenated values

### Common Gotcha

**Trailing commas:**
```sql
-- WRONG: Trailing comma on last item
{% for col in columns %}
  {{ col }},  -- Comma after last item = SQL error!
{% endfor %}

-- CORRECT: Use loop.last
{% for col in columns %}
  {{ col }}{% if not loop.last %},{% endif %}
{% endfor %}
```

**run_query in development:**
```sql
-- run_query executes at compile time, not run time!
-- Be careful with performance on large tables
{% set results = run_query("SELECT * FROM huge_table") %}  -- Dangerous!
```
