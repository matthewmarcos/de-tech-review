# Question: Calling dbt Macros

**Difficulty:** Easy
**Time:** 2 minutes

---

## Question

How do you CALL a dbt macro named `generate_schema_name` in your model?

### Options

A) `{% generate_schema_name('my_schema') %}`
B) `{{ generate_schema_name('my_schema') }}`
C) `{# generate_schema_name('my_schema') #}`
D) `{{ macro generate_schema_name('my_schema') }}`

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: B**

### Explanation

**Jinja delimiters in dbt:**

| Delimiter | Purpose | Example |
|-----------|---------|---------|
| `{{ }}` | **Expressions** - Output/call macros | `{{ ref('users') }}` |
| `{% %}` | **Statements** - Control flow, definitions | `{% if ... %}` |
| `{# #}` | **Comments** - Ignored by compiler | `{# This is a comment #}` |

**Calling macros:**
```sql
-- Call macro and use its output
SELECT {{ generate_surrogate_key(['col1', 'col2']) }} AS id
FROM {{ ref('my_model') }}

-- With arguments
{{ my_macro(arg1='value1', arg2='value2') }}
```

**Defining macros (in macros/ folder):**
```sql
{% macro generate_schema_name(custom_schema) %}
    {% if custom_schema %}
        {{ custom_schema }}
    {% else %}
        {{ target.schema }}
    {% endif %}
{% endmacro %}
```

### Why other answers are wrong:

- **A)** `{% %}` is for statements/definitions, not calling macros
- **C)** `{# #}` is for comments - this would be ignored entirely!
- **D)** `macro` keyword is for definition, not calling

### Common Gotcha

Using `{% %}` to call macros!

- `{% %}` is for: if, for, set, macro definition, call with side effects
- `{{ }}` is for: outputting values, calling macros that return values
