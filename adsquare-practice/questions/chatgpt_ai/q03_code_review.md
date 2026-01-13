# Question: Handling AI-Generated Code

**Difficulty:** Easy
**Time:** 2 minutes

---

## Question

How should you handle AI-generated code before using it?

### Options

A) Use directly if it looks reasonable
B) Always review, test, and validate before use
C) Only review if AI confidence score is low
D) Have AI review its own code for errors

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: B**

### Explanation

**Always review, test, and validate!**

### Review checklist:

1. **Correctness**
   - Does the logic match your requirements?
   - Are edge cases handled?
   - Is the output format correct?

2. **Security**
   - SQL injection vulnerabilities?
   - Proper input validation?
   - Secure credential handling?

3. **Performance**
   - Efficient algorithms?
   - Avoiding N+1 queries?
   - Memory considerations?

4. **Style**
   - Matches your codebase conventions?
   - Proper error handling?
   - Adequate logging?

5. **Dependencies**
   - Using correct library versions?
   - No deprecated functions?
   - Compatible with your stack?

### Why other answers are wrong:

- **A)** "Looks reasonable" isn't sufficient; AI makes subtle errors
- **C)** AI doesn't provide reliable confidence scores for code quality
- **D)** AI reviewing itself has same blind spots as original generation

### Common AI code issues:

```python
# AI might generate deprecated code
df.append(other_df)  # Deprecated in pandas 2.0!

# AI might use wrong parameter names
plt.scatter(x, y, size=100)  # Should be 's=100'

# AI might hallucinate functions
df.filter_rows(condition)  # This doesn't exist!
```

### Best practice workflow:

1. Generate code with AI
2. Read and understand every line
3. Run tests (write them if needed)
4. Check against documentation
5. Then integrate into codebase

### Common Gotcha

AI is CONFIDENT even when WRONG!
Plausible-looking code can have subtle bugs.
