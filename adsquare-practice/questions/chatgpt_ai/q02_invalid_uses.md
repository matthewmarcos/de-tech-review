# Question: Risky or Invalid AI Uses

**Difficulty:** Easy
**Time:** 2 minutes

---

## Question

Which AI uses are RISKY or INAPPROPRIATE for data science work?

**(Select ALL that apply)**

### Options

A) Asking AI to write production database migrations
B) Sharing proprietary company data in prompts
C) Trusting AI output without testing
D) Using AI to understand a new library's API
E) Letting AI make security/authentication decisions
F) Using AI-generated code for quick prototypes (with review)

---

## Your Answer

**Answer:** ___ (List all that apply)

---

## Solution

**Correct Answers: A, B, C, E**

### Explanation

**❌ RISKY uses:**

| Use Case | Risk |
|----------|------|
| **A) Production migrations** | Data loss, schema corruption, hard to undo |
| **B) Proprietary data** | Data leakage, privacy violations, IP exposure |
| **C) No testing** | Bugs, security holes, incorrect results |
| **E) Security decisions** | Vulnerabilities, compliance issues |

**✅ APPROPRIATE uses:**

| Use Case | Why It's OK |
|----------|-------------|
| **D) Learning APIs** | Educational, no direct production impact |
| **F) Prototypes with review** | Fast iteration, code is validated before use |

### Specific risks explained:

**A) Production migrations:**
- AI doesn't know your current schema state
- May generate destructive operations (DROP, TRUNCATE)
- No understanding of data dependencies
- Always write migrations manually or use schema diff tools

**B) Proprietary data:**
- Data may be logged/stored by AI provider
- Violates data protection policies (GDPR, etc.)
- Competitive information exposure
- Use synthetic/anonymized data instead

**C) No testing:**
- AI hallucinates functions that don't exist
- Logic errors in complex transformations
- Edge cases not handled
- Always test before deploying

**E) Security decisions:**
- AI may suggest insecure patterns
- May not know latest vulnerabilities
- Authentication/authorization is critical
- Use security experts and established frameworks

### Common Gotcha

Thinking "AI said it, so it must be right"!
AI is confident even when wrong.
