# Question: Using AI for Debugging

**Difficulty:** Easy
**Time:** 2 minutes

---

## Question

What is a VALID use of ChatGPT for debugging?

### Options

A) Paste your entire codebase and ask "fix all bugs"
B) Share production database credentials for AI to debug queries
C) Explain error messages and suggest investigation approaches
D) Let AI directly access and modify your production code

---

## Your Answer

**Answer:** ___ (A, B, C, or D)

---

## Solution

**Correct Answer: C**

### Explanation

**Valid debugging uses:**

| Task | How to Use AI |
|------|---------------|
| Error explanation | "What does this error mean: [error message]?" |
| Stack trace analysis | "Help me understand this traceback" |
| Debugging strategies | "How would you debug [symptom]?" |
| Code review | "What could cause [behavior] in this function?" |

### Effective prompting for debugging:

```
Good prompt:
"I'm getting a KeyError: 'user_id' when running this pandas merge:
[code snippet]
The DataFrames have these columns: [list columns]
What might be causing this?"

Bad prompt:
"My code doesn't work, fix it"
```

### Why other answers are wrong:

**A) Paste entire codebase:**
- Too much context, unfocused
- May contain sensitive information
- AI won't understand your architecture
- Better: Isolate the problematic code

**B) Share credentials:**
- NEVER share credentials anywhere!
- Major security violation
- Use anonymized examples instead

**D) Direct access to production:**
- AI can't access external systems (it's just text)
- Even if it could, this would be dangerous
- All changes must go through proper review

### Best practices for AI-assisted debugging:

1. **Isolate** the problem to minimal reproducible example
2. **Anonymize** any sensitive data
3. **Provide context** (versions, environment, expected vs actual)
4. **Ask specific questions** rather than "fix this"
5. **Verify suggestions** before implementing

### Common Gotcha

Expecting AI to debug without sufficient context!
AI doesn't know your data, environment, or dependencies.
