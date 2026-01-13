# Question: Jinja Syntax in dbt

**Difficulty:** Easy
**Time:** 2 minutes

---

## Question

What is the difference between `{{ }}` and `{% %}` in dbt/Jinja?

### Options

A) `{{ }}` for SQL, `{% %}` for Python
B) `{{ }}` for expressions/output, `{% %}` for statements/logic
C) `{{ }}` for strings, `{% %}` for numbers
D) They are interchangeable

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: B**

### Explanation

**Jinja delimiters:**

| Syntax | Name | Purpose | Outputs? |
|--------|------|---------|----------|
| `{{ }}` | Expression | Output values, call macros | Yes |
| `{% %}` | Statement | Control flow, logic | No (usually) |
| `{# #}` | Comment | Notes, ignored code | No |

### `{{ }}` - Expressions (Output)

```sql
-- Variable output
SELECT {{ my_variable }}

-- Macro calls that return values
FROM {{ ref('users') }}
WHERE status IN {{ list_of_values }}

-- Filters
{{ 'hello' | upper }}  -- Outputs: HELLO
```

### `{% %}` - Statements (Logic)

```sql
-- Conditionals
{% if target.name == 'prod' %}
    SELECT * FROM prod_table
{% else %}
    SELECT * FROM dev_table
{% endif %}

-- Loops
{% for col in columns %}
    {{ col }},
{% endfor %}

-- Variable assignment
{% set my_list = ['a', 'b', 'c'] %}

-- Macro definition
{% macro my_macro() %}
    ...
{% endmacro %}
```

### Why other answers are wrong:

- **A)** Both are Jinja/templating, not language-specific
- **C)** Both work with any data type
- **D)** Very different purposes!

### Common Gotcha

Using `{% %}` when you want output:
```sql
-- WRONG: Won't output anything!
{% ref('users') %}

-- CORRECT: Outputs the table reference
{{ ref('users') }}
```
