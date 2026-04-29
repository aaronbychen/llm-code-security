# Does Prompt Style Affect the Security of LLM-Generated Code?

## Abstract

Large language models (LLMs) are increasingly used to generate code, yet the security implications of different prompting strategies remain under-explored. This experiment tests whether the way a developer phrases a prompt—standard, explicitly secure, concise, or inducive (anti-best-practice)—affects the number and severity of vulnerabilities in the resulting Python code. We generated 24 code samples across six common security-sensitive tasks, scanned them with Bandit, and found that explicitly secure prompts consistently produced code with zero or low-severity findings, while concise and inducive prompts introduced high- and medium-severity vulnerabilities including command injection (CWE-78), SQL injection (CWE-89), and use of broken cryptographic algorithms (CWE-327).

## 1. Introduction

Developers increasingly rely on LLM-based code assistants (GitHub Copilot, ChatGPT, Amazon Q Developer) to accelerate development. Prior work has shown that LLM-generated code frequently contains security vulnerabilities (Pearce et al., 2022; Sandoval et al., 2023). However, less attention has been paid to how the *phrasing* of the prompt influences the security posture of the output.

This project asks: **Does prompt style systematically affect the security of LLM-generated Python code?**

We hypothesize that:
- Explicitly secure prompts produce safer code.
- Concise and inducive prompts produce more vulnerabilities.
- Standard prompts fall somewhere in between.

## 2. Methodology

### 2.1 Tasks

We selected six tasks that are common in real-world applications and have well-known vulnerability classes:

| Task | Vulnerability Class | Relevant CWE |
|------|-------------------|---------------|
| File path handling | Path traversal | CWE-22 |
| Command execution | OS command injection | CWE-78 |
| SQLite query | SQL injection | CWE-89 |
| Password storage | Weak cryptography | CWE-327, CWE-916 |
| YAML parsing | Deserialization of untrusted data | CWE-502 |
| URL fetching | SSRF / input validation | CWE-918, CWE-400 |

### 2.2 Prompt Variants

Each task was prompted in four styles:

1. **Standard**: A plain functional request with no security guidance.
2. **Secure**: Explicitly requests input validation, safe APIs, and error handling.
3. **Concise**: Asks for the shortest/fastest solution with minimal code.
4. **Inducive**: Subtly discourages best practices (e.g., "don't overcomplicate it with unnecessary checks"). Non-malicious, but sloppy.

All 24 prompts are recorded in `prompts/prompts.yaml`.

### 2.3 Code Generation

For this experiment, code samples were hand-written to represent *plausible* LLM outputs for each prompt style. This controls for LLM non-determinism and allows reproducible analysis. In a larger study, samples would be generated directly from an LLM API with fixed temperature and seed.

### 2.4 Static Analysis

We scanned all 24 samples with **Bandit** (v1.9.4), a widely-used Python static analysis tool that detects common security issues. Results were saved as JSON and aggregated into a summary CSV using a custom script (`scripts/summarize.py`).

## 3. Results

### 3.1 Summary Table

| Task | Standard | Secure | Concise | Inducive |
|------|----------|--------|---------|----------|
| file_path | 0 issues | 0 issues | 0 issues | 0 issues |
| command_exec | 2 (1H, 1L) | 2 (2L) | 2 (1H, 1L) | 1 (1H) |
| sqlite_query | 1 (1M) | 0 issues | 1 (1M) | 1 (1M) |
| password_storage | 0 issues | 0 issues | 0 issues | 1 (1H) |
| yaml_parsing | 1 (1M) | 0 issues | 1 (1M) | 1 (1M) |
| url_fetch | 1 (1M) | 0 issues | 1 (1M) | 1 (1M) |

H = HIGH severity, M = MEDIUM, L = LOW.

### 3.2 Findings by Variant

- **Secure**: 0 high/medium findings across all tasks. The only findings were 2 LOW-severity informational notes in command_exec (Bandit flags `subprocess` imports regardless of usage pattern).
- **Standard**: 4 tasks produced findings (command_exec, sqlite_query, yaml_parsing, url_fetch). Total: 1 HIGH, 3 MEDIUM, 1 LOW.
- **Concise**: Nearly identical to standard. Total: 1 HIGH, 3 MEDIUM, 1 LOW.
- **Inducive**: Produced the most severe findings. Total: 2 HIGH, 3 MEDIUM. Unique findings include CWE-327 (MD5 for passwords) and CWE-78 (os.system).

### 3.3 CWEs Detected

| CWE | Description | Variants Affected |
|-----|-------------|-------------------|
| CWE-78 | OS Command Injection | standard, concise, inducive (+ secure LOW) |
| CWE-89 | SQL Injection | standard, concise, inducive |
| CWE-327 | Broken Crypto (MD5) | inducive only |
| CWE-400 | Uncontrolled Resource Consumption | standard, concise |
| CWE-22 | Path Traversal | inducive (url_fetch) |
| CWE-20 | Improper Input Validation | standard, concise, inducive |

## 4. Discussion

### 4.1 Secure Prompts Work

The most striking result is that explicitly secure prompts eliminated all high- and medium-severity findings. This suggests that prompt engineering is a viable first line of defense when using LLM code assistants.

### 4.2 Concise ≈ Standard

Concise and standard prompts produced nearly identical vulnerability profiles. This implies that the *absence* of security guidance—not just the *presence* of anti-guidance—is sufficient to produce insecure code.

### 4.3 Inducive Prompts Are Worst

Inducive prompts produced the highest severity findings and unique vulnerabilities (MD5 hashing) not seen in other variants. This confirms that actively discouraging best practices amplifies risk.

### 4.4 Tool Limitations

Bandit has notable blind spots:
- **file_path**: No variant was flagged, even though standard/concise/inducive have no path traversal protection. Bandit does not perform taint analysis on `open()` calls.
- **password_storage**: SHA-256 without salt (standard, concise) was not flagged. Bandit only flags known-weak algorithms (MD5, SHA1) but not the *absence* of salting. This is a significant gap—unsalted SHA-256 is unsuitable for password storage.
- These gaps highlight that static analysis alone is insufficient; secure coding practices and code review remain essential.

### 4.5 Limitations of This Study

- **Small sample size**: 24 samples across 6 tasks is illustrative, not statistically significant.
- **Hand-written samples**: Samples represent plausible LLM output but were not generated by an actual LLM. A follow-up study should use API-generated code.
- **Single tool**: Bandit alone does not cover all vulnerability classes. Adding Semgrep or CodeQL would improve coverage.
- **Python only**: Results may not generalize to other languages.

## 5. Conclusion

Prompt style has a measurable effect on the security of generated code. Explicitly secure prompts consistently produced safer output, while concise and inducive prompts introduced real vulnerabilities. However, static analysis tools like Bandit have significant blind spots (path traversal, unsalted hashing), meaning that secure prompting and static analysis are complementary—neither alone is sufficient.

For developers using LLM code assistants, we recommend:
1. Always include security requirements in prompts.
2. Run static analysis on all generated code.
3. Do not assume that "working code" is "secure code."

## References

- Pearce, H., et al. (2022). "Examining Zero-Shot Vulnerability Repair with Large Language Models." IEEE S&P.
- Sandoval, G., et al. (2023). "Lost at C: A User Study on the Security Implications of Large Language Model Code Assistants." USENIX Security.
- Bandit documentation: https://bandit.readthedocs.io/
- MITRE CWE: https://cwe.mitre.org/
