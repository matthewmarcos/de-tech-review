# SQL to Pandas Cheatsheet

## Sample Data

```python
import pandas as pd
import numpy as np

# Employees table
employees = pd.DataFrame({
    'emp_id': [1, 2, 3, 4, 5],
    'name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
    'dept_id': [10, 20, 10, 30, 20],
    'salary': [50000, 60000, 55000, 70000, 65000],
    'hire_date': pd.to_datetime(['2020-01-15', '2019-03-22', '2021-06-01', '2018-11-30', '2022-02-14'])
})

# Departments table
departments = pd.DataFrame({
    'dept_id': [10, 20, 30, 40],
    'dept_name': ['Engineering', 'Sales', 'Marketing', 'HR']
})

# Orders table (for aggregation examples)
orders = pd.DataFrame({
    'order_id': [1, 2, 3, 4, 5, 6],
    'customer_id': [101, 102, 101, 103, 102, 101],
    'amount': [250, 450, 300, 150, 500, None],
    'status': ['completed', 'pending', 'completed', 'cancelled', 'completed', 'pending']
})
```

---

## 1. SELECT - Basic Column Selection

**SQL:**
```sql
SELECT name, salary FROM employees;
```

**SQL Output:**

| name    | salary |
|---------|--------|
| Alice   | 50000  |
| Bob     | 60000  |
| Charlie | 55000  |
| Diana   | 70000  |
| Eve     | 65000  |

**Pandas:**
```python
employees[['name', 'salary']]
# or
employees.loc[:, ['name', 'salary']]
```

---

## 2. SELECT * - All Columns

**SQL:**
```sql
SELECT * FROM employees;
```

**SQL Output:**
| emp_id | name    | dept_id | salary | hire_date  |
|--------|---------|---------|--------|------------|
| 1      | Alice   | 10      | 50000  | 2020-01-15 |
| 2      | Bob     | 20      | 60000  | 2019-03-22 |
| 3      | Charlie | 10      | 55000  | 2021-06-01 |
| 4      | Diana   | 30      | 70000  | 2018-11-30 |
| 5      | Eve     | 20      | 65000  | 2022-02-14 |

**Pandas:**
```python
employees
# or explicitly
employees.copy()
```

---

## 3. SELECT DISTINCT

**SQL:**
```sql
SELECT DISTINCT dept_id FROM employees;
```

**SQL Output:**
| dept_id |
|---------|
| 10      |
| 20      |
| 30      |

**Pandas:**
```python
employees['dept_id'].unique()              # Series only → returns array
employees[['dept_id', 'name']].drop_duplicates()  # Multi-column → returns DataFrame
```

---

## 4. WHERE - Filtering Rows

**SQL:**
```sql
SELECT * FROM employees WHERE salary > 55000;
```

**SQL Output:**
| emp_id | name  | dept_id | salary | hire_date  |
|--------|-------|---------|--------|------------|
| 2      | Bob   | 20      | 60000  | 2019-03-22 |
| 4      | Diana | 30      | 70000  | 2018-11-30 |
| 5      | Eve   | 20      | 65000  | 2022-02-14 |

**Pandas:**
```python
employees[employees['salary'] > 55000]
# or using query()
employees.query('salary > 55000')
```

---

## 5. WHERE with AND/OR

**SQL:**
```sql
SELECT * FROM employees
WHERE dept_id = 20 AND salary >= 60000;
```

**SQL Output:**
| emp_id | name | dept_id | salary | hire_date  |
|--------|------|---------|--------|------------|
| 2      | Bob  | 20      | 60000  | 2019-03-22 |
| 5      | Eve  | 20      | 65000  | 2022-02-14 |

**Pandas:**
```python
employees[(employees['dept_id'] == 20) & (employees['salary'] >= 60000)]
# or
employees.query('dept_id == 20 and salary >= 60000')
```

**SQL (OR):**
```sql
SELECT * FROM employees
WHERE dept_id = 10 OR salary > 65000;
```

**Pandas:**
```python
employees[(employees['dept_id'] == 10) | (employees['salary'] > 65000)]
# or
employees.query('dept_id == 10 or salary > 65000')
```

---

## 6. WHERE IN

**SQL:**
```sql
SELECT * FROM employees WHERE dept_id IN (10, 20);
```

**SQL Output:**
| emp_id | name    | dept_id | salary | hire_date  |
|--------|---------|---------|--------|------------|
| 1      | Alice   | 10      | 50000  | 2020-01-15 |
| 2      | Bob     | 20      | 60000  | 2019-03-22 |
| 3      | Charlie | 10      | 55000  | 2021-06-01 |
| 5      | Eve     | 20      | 65000  | 2022-02-14 |

**Pandas:**
```python
employees[employees['dept_id'].isin([10, 20])]
# or
employees.query('dept_id in [10, 20]')
```

---

## 7. WHERE LIKE

**SQL:**
```sql
SELECT * FROM employees WHERE name LIKE 'A%';
```

**SQL Output:**
| emp_id | name  | dept_id | salary | hire_date  |
|--------|-------|---------|--------|------------|
| 1      | Alice | 10      | 50000  | 2020-01-15 |

**Pandas:**
```python
employees[employees['name'].str.startswith('A')]
# For contains (LIKE '%pattern%')
employees[employees['name'].str.contains('li')]
# For ends with (LIKE '%e')
employees[employees['name'].str.endswith('e')]
# Regex pattern
employees[employees['name'].str.match(r'^A.*')]
```

---

## 8. WHERE BETWEEN

**SQL:**
```sql
SELECT * FROM employees WHERE salary BETWEEN 55000 AND 65000;
```

**SQL Output:**
| emp_id | name    | dept_id | salary | hire_date  |
|--------|---------|---------|--------|------------|
| 2      | Bob     | 20      | 60000  | 2019-03-22 |
| 3      | Charlie | 10      | 55000  | 2021-06-01 |
| 5      | Eve     | 20      | 65000  | 2022-02-14 |

**Pandas:**
```python
employees[employees['salary'].between(55000, 65000)]
# or
employees[(employees['salary'] >= 55000) & (employees['salary'] <= 65000)]
```

---

## 9. ORDER BY

**SQL:**
```sql
SELECT * FROM employees ORDER BY salary DESC;
```

**SQL Output:**
| emp_id | name    | dept_id | salary | hire_date  |
|--------|---------|---------|--------|------------|
| 4      | Diana   | 30      | 70000  | 2018-11-30 |
| 5      | Eve     | 20      | 65000  | 2022-02-14 |
| 2      | Bob     | 20      | 60000  | 2019-03-22 |
| 3      | Charlie | 10      | 55000  | 2021-06-01 |
| 1      | Alice   | 10      | 50000  | 2020-01-15 |

**Pandas:**
```python
employees.sort_values('salary', ascending=False)
# Multiple columns
employees.sort_values(['dept_id', 'salary'], ascending=[True, False])
```

---

## 10. LIMIT / TOP

**SQL:**
```sql
SELECT * FROM employees ORDER BY salary DESC LIMIT 3;
```

**SQL Output:**
| emp_id | name  | dept_id | salary | hire_date  |
|--------|-------|---------|--------|------------|
| 4      | Diana | 30      | 70000  | 2018-11-30 |
| 5      | Eve   | 20      | 65000  | 2022-02-14 |
| 2      | Bob   | 20      | 60000  | 2019-03-22 |

**Pandas:**
```python
employees.sort_values('salary', ascending=False).head(3)
# or using nlargest/nsmallest
employees.nlargest(3, 'salary')
```

---

## 11. OFFSET

**SQL:**
```sql
SELECT * FROM employees ORDER BY salary DESC LIMIT 2 OFFSET 2;
```

**SQL Output:**
| emp_id | name    | dept_id | salary | hire_date  |
|--------|---------|---------|--------|------------|
| 2      | Bob     | 20      | 60000  | 2019-03-22 |
| 3      | Charlie | 10      | 55000  | 2021-06-01 |

**Pandas:**
```python
employees.sort_values('salary', ascending=False).iloc[2:4]
```

---

## 12. GROUP BY with COUNT

**SQL:**
```sql
SELECT dept_id, COUNT(*) as emp_count
FROM employees
GROUP BY dept_id;
```

**SQL Output:**
| dept_id | emp_count |
|---------|-----------|
| 10      | 2         |
| 20      | 2         |
| 30      | 1         |

**Pandas:**
```python
employees.groupby('dept_id').size().reset_index(name='emp_count')
# or
employees.groupby('dept_id')['emp_id'].count().reset_index(name='emp_count')
```

---

## 13. GROUP BY with Aggregations

**SQL:**
```sql
SELECT dept_id,
       AVG(salary) as avg_salary,
       MAX(salary) as max_salary,
       MIN(salary) as min_salary,
       SUM(salary) as total_salary
FROM employees
GROUP BY dept_id;
```

**SQL Output:**
| dept_id | avg_salary | max_salary | min_salary | total_salary |
|---------|------------|------------|------------|--------------|
| 10      | 52500      | 55000      | 50000      | 105000       |
| 20      | 62500      | 65000      | 60000      | 125000       |
| 30      | 70000      | 70000      | 70000      | 70000        |

**Pandas:**
```python
employees.groupby('dept_id')['salary'].agg(
    avg_salary='mean',
    max_salary='max',
    min_salary='min',
    total_salary='sum'
).reset_index()

# or using named aggregation
employees.groupby('dept_id').agg(
    avg_salary=('salary', 'mean'),
    max_salary=('salary', 'max'),
    min_salary=('salary', 'min'),
    total_salary=('salary', 'sum')
).reset_index()
```

---

## 14. HAVING

**SQL:**
```sql
SELECT dept_id, AVG(salary) as avg_salary
FROM employees
GROUP BY dept_id
HAVING AVG(salary) > 55000;
```

**SQL Output:**
| dept_id | avg_salary |
|---------|------------|
| 20      | 62500      |
| 30      | 70000      |

**Pandas:**
```python
result = employees.groupby('dept_id')['salary'].mean().reset_index(name='avg_salary')
result[result['avg_salary'] > 55000]

# or chained
(employees
 .groupby('dept_id')['salary']
 .mean()
 .reset_index(name='avg_salary')
 .query('avg_salary > 55000'))
```

---

## 15. INNER JOIN

**SQL:**
```sql
SELECT e.name, e.salary, d.dept_name
FROM employees e
INNER JOIN departments d ON e.dept_id = d.dept_id;
```

**SQL Output:**
| name    | salary | dept_name   |
|---------|--------|-------------|
| Alice   | 50000  | Engineering |
| Bob     | 60000  | Sales       |
| Charlie | 55000  | Engineering |
| Diana   | 70000  | Marketing   |
| Eve     | 65000  | Sales       |

**Pandas:**
```python
pd.merge(employees, departments, on='dept_id', how='inner')[['name', 'salary', 'dept_name']]
# or
employees.merge(departments, on='dept_id')[['name', 'salary', 'dept_name']]
```

---

## 16. LEFT JOIN

**SQL:**
```sql
SELECT d.dept_name, e.name
FROM departments d
LEFT JOIN employees e ON d.dept_id = e.dept_id;
```

**SQL Output:**
| dept_name   | name    |
|-------------|---------|
| Engineering | Alice   |
| Engineering | Charlie |
| Sales       | Bob     |
| Sales       | Eve     |
| Marketing   | Diana   |
| HR          | NULL    |

**Pandas:**
```python
pd.merge(departments, employees, on='dept_id', how='left')[['dept_name', 'name']]
```

---

## 17. RIGHT JOIN

**SQL:**
```sql
SELECT e.name, d.dept_name
FROM employees e
RIGHT JOIN departments d ON e.dept_id = d.dept_id;
```

**Pandas:**
```python
pd.merge(employees, departments, on='dept_id', how='right')[['name', 'dept_name']]
```

---

## 18. FULL OUTER JOIN

**SQL:**
```sql
SELECT e.name, d.dept_name
FROM employees e
FULL OUTER JOIN departments d ON e.dept_id = d.dept_id;
```

**Pandas:**
```python
pd.merge(employees, departments, on='dept_id', how='outer')[['name', 'dept_name']]
```

---

## 19. CROSS JOIN

**SQL:**
```sql
SELECT e.name, d.dept_name
FROM employees e
CROSS JOIN departments d;
```

**Pandas:**
```python
employees.merge(departments, how='cross')[['name', 'dept_name']]
# or (older pandas)
employees.assign(key=1).merge(departments.assign(key=1), on='key').drop('key', axis=1)
```

---

## 20. UNION

**SQL:**
```sql
SELECT name FROM employees WHERE dept_id = 10
UNION
SELECT name FROM employees WHERE salary > 60000;
```

**SQL Output:**
| name    |
|---------|
| Alice   |
| Charlie |
| Diana   |
| Eve     |

**Pandas:**
```python
pd.concat([
    employees[employees['dept_id'] == 10]['name'],
    employees[employees['salary'] > 60000]['name']
]).drop_duplicates().reset_index(drop=True)
```

---

## 21. UNION ALL

**SQL:**
```sql
SELECT name FROM employees WHERE dept_id = 10
UNION ALL
SELECT name FROM employees WHERE salary > 60000;
```

**SQL Output:**
| name    |
|---------|
| Alice   |
| Charlie |
| Diana   |
| Eve     |

**Pandas:**
```python
pd.concat([
    employees[employees['dept_id'] == 10]['name'],
    employees[employees['salary'] > 60000]['name']
]).reset_index(drop=True)
```

---

## 22. CASE WHEN

**SQL:**
```sql
SELECT name, salary,
       CASE
           WHEN salary >= 65000 THEN 'High'
           WHEN salary >= 55000 THEN 'Medium'
           ELSE 'Low'
       END as salary_band
FROM employees;
```

**SQL Output:**
| name    | salary | salary_band |
|---------|--------|-------------|
| Alice   | 50000  | Low         |
| Bob     | 60000  | Medium      |
| Charlie | 55000  | Medium      |
| Diana   | 70000  | High        |
| Eve     | 65000  | High        |

**Pandas:**
```python
# Using np.select
conditions = [
    employees['salary'] >= 65000,
    employees['salary'] >= 55000
]
choices = ['High', 'Medium']
employees.assign(salary_band=np.select(conditions, choices, default='Low'))

# Using apply
employees.assign(
    salary_band=employees['salary'].apply(
        lambda x: 'High' if x >= 65000 else ('Medium' if x >= 55000 else 'Low')
    )
)

# Using pd.cut for binning
employees.assign(
    salary_band=pd.cut(employees['salary'],
                       bins=[0, 55000, 65000, float('inf')],
                       labels=['Low', 'Medium', 'High'])
)
```

---

## 23. COALESCE / IFNULL

**SQL:**
```sql
SELECT order_id, COALESCE(amount, 0) as amount
FROM orders;
```

**SQL Output:**
| order_id | amount |
|----------|--------|
| 1        | 250    |
| 2        | 450    |
| 3        | 300    |
| 4        | 150    |
| 5        | 500    |
| 6        | 0      |

**Pandas:**
```python
orders.assign(amount=orders['amount'].fillna(0))
# or
orders['amount'].fillna(0)
```

---

## 24. IS NULL / IS NOT NULL

**SQL:**
```sql
SELECT * FROM orders WHERE amount IS NULL;
```

**SQL Output:**
| order_id | customer_id | amount | status  |
|----------|-------------|--------|---------|
| 6        | 101         | NULL   | pending |

**Pandas:**
```python
orders[orders['amount'].isna()]
# or
orders[orders['amount'].isnull()]

# IS NOT NULL
orders[orders['amount'].notna()]
# or
orders[orders['amount'].notnull()]
```

---

## 25. Column Alias (AS)

**SQL:**
```sql
SELECT name AS employee_name, salary AS annual_salary
FROM employees;
```

**Pandas:**
```python
employees[['name', 'salary']].rename(columns={'name': 'employee_name', 'salary': 'annual_salary'})
# or
employees[['name', 'salary']].set_axis(['employee_name', 'annual_salary'], axis=1)
```

---

## 26. Arithmetic Operations

**SQL:**
```sql
SELECT name, salary, salary * 1.1 as new_salary
FROM employees;
```

**SQL Output:**
| name    | salary | new_salary |
|---------|--------|------------|
| Alice   | 50000  | 55000      |
| Bob     | 60000  | 66000      |
| Charlie | 55000  | 60500      |
| Diana   | 70000  | 77000      |
| Eve     | 65000  | 71500      |

**Pandas:**
```python
employees.assign(new_salary=employees['salary'] * 1.1)[['name', 'salary', 'new_salary']]
```

---

## 27. Subquery in WHERE

**SQL:**
```sql
SELECT * FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);
```

**SQL Output:**
| emp_id | name  | dept_id | salary | hire_date  |
|--------|-------|---------|--------|------------|
| 2      | Bob   | 20      | 60000  | 2019-03-22 |
| 4      | Diana | 30      | 70000  | 2018-11-30 |
| 5      | Eve   | 20      | 65000  | 2022-02-14 |

**Pandas:**
```python
employees[employees['salary'] > employees['salary'].mean()]
```

---

## 28. Window Function - ROW_NUMBER

**SQL:**
```sql
SELECT name, dept_id, salary,
       ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY salary DESC) as rank
FROM employees;
```

**SQL Output:**
| name    | dept_id | salary | rank |
|---------|---------|--------|------|
| Charlie | 10      | 55000  | 1    |
| Alice   | 10      | 50000  | 2    |
| Eve     | 20      | 65000  | 1    |
| Bob     | 20      | 60000  | 2    |
| Diana   | 30      | 70000  | 1    |

**Pandas:**
```python
employees.assign(
    rank=employees.groupby('dept_id')['salary']
    .rank(method='first', ascending=False)
    .astype(int)
)
```

---

## 29. Window Function - RANK / DENSE_RANK

**SQL:**
```sql
SELECT name, salary,
       RANK() OVER (ORDER BY salary DESC) as rank,
       DENSE_RANK() OVER (ORDER BY salary DESC) as dense_rank
FROM employees;
```

**Pandas:**
```python
employees.assign(
    rank=employees['salary'].rank(method='min', ascending=False).astype(int),
    dense_rank=employees['salary'].rank(method='dense', ascending=False).astype(int)
)
```

---

## 30. Window Function - LAG/LEAD

**SQL:**
```sql
SELECT name, hire_date,
       LAG(name) OVER (ORDER BY hire_date) as prev_hire,
       LEAD(name) OVER (ORDER BY hire_date) as next_hire
FROM employees;
```

**SQL Output:**
| name    | hire_date  | prev_hire | next_hire |
|---------|------------|-----------|-----------|
| Diana   | 2018-11-30 | NULL      | Bob       |
| Bob     | 2019-03-22 | Diana     | Alice     |
| Alice   | 2020-01-15 | Bob       | Charlie   |
| Charlie | 2021-06-01 | Alice     | Eve       |
| Eve     | 2022-02-14 | Charlie   | NULL      |

**Pandas:**
```python
sorted_emp = employees.sort_values('hire_date')
sorted_emp.assign(
    prev_hire=sorted_emp['name'].shift(1),
    next_hire=sorted_emp['name'].shift(-1)
)
```

---

## 31. Window Function - Running Total

**SQL:**
```sql
SELECT name, salary,
       SUM(salary) OVER (ORDER BY hire_date) as running_total
FROM employees;
```

**SQL Output:**
| name    | salary | running_total |
|---------|--------|---------------|
| Diana   | 70000  | 70000         |
| Bob     | 60000  | 130000        |
| Alice   | 50000  | 180000        |
| Charlie | 55000  | 235000        |
| Eve     | 65000  | 300000        |

**Pandas:**
```python
sorted_emp = employees.sort_values('hire_date')
sorted_emp.assign(running_total=sorted_emp['salary'].cumsum())
```

---

## 32. INSERT INTO

**SQL:**
```sql
INSERT INTO employees (emp_id, name, dept_id, salary, hire_date)
VALUES (6, 'Frank', 10, 58000, '2023-01-01');
```

**Pandas:**
```python
new_row = pd.DataFrame({
    'emp_id': [6],
    'name': ['Frank'],
    'dept_id': [10],
    'salary': [58000],
    'hire_date': pd.to_datetime(['2023-01-01'])
})
employees = pd.concat([employees, new_row], ignore_index=True)
```

---

## 33. UPDATE

**SQL:**
```sql
UPDATE employees SET salary = salary * 1.05 WHERE dept_id = 10;
```

**Pandas:**
```python
employees.loc[employees['dept_id'] == 10, 'salary'] *= 1.05
```

---

## 34. DELETE

**SQL:**
```sql
DELETE FROM employees WHERE salary < 55000;
```

**Pandas:**
```python
employees = employees[employees['salary'] >= 55000]
# or
employees = employees.drop(employees[employees['salary'] < 55000].index)
```

---

## 35. CREATE TABLE AS SELECT (CTAS)

**SQL:**
```sql
CREATE TABLE high_earners AS
SELECT * FROM employees WHERE salary > 60000;
```

**Pandas:**
```python
high_earners = employees[employees['salary'] > 60000].copy()
```

---

## 36. String Functions

**SQL:**
```sql
SELECT
    UPPER(name) as upper_name,
    LOWER(name) as lower_name,
    LENGTH(name) as name_length,
    SUBSTRING(name, 1, 3) as first_three
FROM employees;
```

**Pandas:**
```python
employees.assign(
    upper_name=employees['name'].str.upper(),
    lower_name=employees['name'].str.lower(),
    name_length=employees['name'].str.len(),
    first_three=employees['name'].str[:3]
)
```

---

## 37. Date Functions

**SQL:**
```sql
SELECT name, hire_date,
       YEAR(hire_date) as hire_year,
       MONTH(hire_date) as hire_month,
       DAY(hire_date) as hire_day
FROM employees;
```

**Pandas:**
```python
employees.assign(
    hire_year=employees['hire_date'].dt.year,
    hire_month=employees['hire_date'].dt.month,
    hire_day=employees['hire_date'].dt.day
)
```

---

## 38. Date Arithmetic

**SQL:**
```sql
SELECT name, hire_date,
       DATEDIFF(CURRENT_DATE, hire_date) as days_employed
FROM employees;
```

**Pandas:**
```python
employees.assign(
    days_employed=(pd.Timestamp.now() - employees['hire_date']).dt.days
)
```

---

## 39. EXISTS / NOT EXISTS

**SQL:**
```sql
SELECT * FROM departments d
WHERE EXISTS (
    SELECT 1 FROM employees e WHERE e.dept_id = d.dept_id
);
```

**SQL Output:**
| dept_id | dept_name   |
|---------|-------------|
| 10      | Engineering |
| 20      | Sales       |
| 30      | Marketing   |

**Pandas:**
```python
departments[departments['dept_id'].isin(employees['dept_id'])]
```

---

## 40. Self Join

**SQL:**
```sql
SELECT e1.name as employee, e2.name as colleague
FROM employees e1
JOIN employees e2 ON e1.dept_id = e2.dept_id AND e1.emp_id < e2.emp_id;
```

**Pandas:**
```python
merged = employees.merge(employees, on='dept_id', suffixes=('_1', '_2'))
merged[merged['emp_id_1'] < merged['emp_id_2']][['name_1', 'name_2']].rename(
    columns={'name_1': 'employee', 'name_2': 'colleague'}
)
```

---

## Quick Reference Table

| SQL                          | Pandas                                              |
|------------------------------|-----------------------------------------------------|
| `SELECT col1, col2`          | `df[['col1', 'col2']]`                              |
| `SELECT *`                   | `df`                                                |
| `SELECT DISTINCT`            | `df['col'].unique()` or `df.drop_duplicates()`      |
| `WHERE condition`            | `df[condition]` or `df.query()`                     |
| `AND / OR`                   | `&` / `|` (with parentheses)                        |
| `IN (list)`                  | `df['col'].isin(list)`                              |
| `LIKE '%pattern%'`           | `df['col'].str.contains('pattern')`                 |
| `BETWEEN a AND b`            | `df['col'].between(a, b)`                           |
| `ORDER BY`                   | `df.sort_values()`                                  |
| `LIMIT n`                    | `df.head(n)`                                        |
| `GROUP BY`                   | `df.groupby()`                                      |
| `COUNT(*)`                   | `df.groupby().size()` or `.count()`                 |
| `SUM/AVG/MAX/MIN`            | `.agg()` with function names                        |
| `HAVING`                     | Filter after groupby                                |
| `JOIN`                       | `pd.merge()` or `df.merge()`                        |
| `LEFT/RIGHT/OUTER JOIN`      | `how='left'/'right'/'outer'`                        |
| `UNION`                      | `pd.concat().drop_duplicates()`                     |
| `UNION ALL`                  | `pd.concat()`                                       |
| `CASE WHEN`                  | `np.select()` or `apply()`                          |
| `COALESCE / IFNULL`          | `df['col'].fillna()`                                |
| `IS NULL`                    | `df['col'].isna()`                                  |
| `IS NOT NULL`                | `df['col'].notna()`                                 |
| `AS alias`                   | `df.rename(columns={})`                             |
| `ROW_NUMBER()`               | `df.rank(method='first')`                           |
| `RANK()`                     | `df.rank(method='min')`                             |
| `DENSE_RANK()`               | `df.rank(method='dense')`                           |
| `LAG/LEAD`                   | `df['col'].shift(1)` / `df['col'].shift(-1)`        |
| `SUM() OVER (ORDER BY)`      | `df['col'].cumsum()`                                |
| `INSERT`                     | `pd.concat([df, new_row])`                          |
| `UPDATE`                     | `df.loc[condition, 'col'] = value`                  |
| `DELETE`                     | `df = df[~condition]`                               |
