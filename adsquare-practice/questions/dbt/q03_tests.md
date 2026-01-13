# Question: dbt Built-in Tests

**Difficulty:** Easy
**Time:** 2 minutes

---

## Question

Which of the following are BUILT-IN dbt tests? (Select all that apply)

### Options

A) unique
B) not_null
C) accepted_values
D) relationships
E) greater_than
F) matches_regex

---

## Your Answer

**Answer:** ___ (List all that apply)

---

## Solution

**Correct Answer: A, B, C, D**

### Explanation

**The 4 built-in dbt tests:**

1. **unique** - Ensures no duplicate values in column
   ```yaml
   - unique
   ```

2. **not_null** - Ensures no NULL values in column
   ```yaml
   - not_null
   ```

3. **accepted_values** - Ensures values are in allowed list
   ```yaml
   - accepted_values:
       values: ['pending', 'completed', 'failed']
   ```

4. **relationships** - Ensures referential integrity (foreign key check)
   ```yaml
   - relationships:
       to: ref('users')
       field: id
   ```

### Example schema.yml:

```yaml
models:
  - name: orders
    columns:
      - name: order_id
        tests:
          - unique
          - not_null
      - name: status
        tests:
          - accepted_values:
              values: ['pending', 'shipped', 'delivered']
      - name: user_id
        tests:
          - relationships:
              to: ref('users')
              field: id
```

### Why E and F are wrong:

- **greater_than** - Not built-in; use dbt-utils or custom test
- **matches_regex** - Not built-in; use dbt-utils or custom test

### Common Gotcha

Thinking there are more built-in tests!

For additional tests, use:
- **dbt-utils** package (many useful tests)
- **dbt-expectations** package (Great Expectations-style)
- Custom singular tests (SQL queries in tests/ folder)
- Custom generic tests (macros)
