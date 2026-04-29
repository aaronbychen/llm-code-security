# Presentation Outline: Does Prompt Style Affect LLM Code Security?

Target: 10–15 minute recorded presentation.

---

## Slide 1 — Title
- Title: "Does Prompt Style Affect the Security of LLM-Generated Code?"
- Names, course, date

## Slide 2 — Motivation (1 min)
- LLM code assistants are widely adopted (Copilot, ChatGPT, Q Developer)
- Studies show 40%+ of LLM-generated code contains vulnerabilities (Pearce et al., 2022)
- Developers often accept suggestions without review
- Question: does *how you ask* change *how safe the code is*?

## Slide 3 — Research Question (30 sec)
- "Does prompt style systematically affect the security of LLM-generated Python code?"
- Hypothesis: secure prompts → safer code; concise/inducive prompts → more vulnerabilities

## Slide 4 — Experiment Design (1.5 min)
- 6 tasks × 4 prompt variants = 24 code samples
- Tasks: file path, command exec, SQLite query, password storage, YAML parsing, URL fetch
- Variants: standard, secure, concise, inducive
- Tool: Bandit static analysis

## Slide 5 — Prompt Examples (1.5 min)
- Show one task (e.g., command_exec) with all 4 prompt variants side by side
- Highlight the key differences: "use subprocess with shell=False" vs. "just use os.system"

## Slide 6 — Code Examples (1.5 min)
- Show the 4 command_exec code samples side by side (or 2 at a time)
- Point out: secure uses allowlist + shlex; inducive uses os.system; standard uses shell=True

## Slide 7 — Bandit Scan Setup (30 sec)
- `bandit -f json -o result.json sample.py`
- Automated with `run_bandit.sh` → JSON per sample → `summarize.py` → CSV

## Slide 8 — Results Table (1.5 min)
- Show the summary table from the report
- Color-code: green (0 issues), yellow (medium), red (high)
- Key takeaway: secure column is clean; inducive column is worst

## Slide 9 — Results by Prompt Style (1 min)
- Bar chart or simple tally:
  - Secure: 0 high, 0 medium
  - Standard: 1 high, 3 medium
  - Concise: 1 high, 3 medium
  - Inducive: 2 high, 3 medium

## Slide 10 — CWEs Found (1 min)
- List the 6 CWEs detected: CWE-78, CWE-89, CWE-327, CWE-400, CWE-22, CWE-20
- Note which are high-impact (command injection, SQL injection)

## Slide 11 — Key Findings (1 min)
1. Secure prompts eliminated all high/medium findings
2. Concise ≈ standard — absence of security guidance is enough to produce insecure code
3. Inducive prompts are worst — actively discouraging best practices amplifies risk

## Slide 12 — Tool Limitations (1 min)
- Bandit missed path traversal in file_path (no taint analysis on open())
- Bandit missed unsalted SHA-256 for passwords (only flags MD5/SHA1)
- Takeaway: static analysis is necessary but not sufficient

## Slide 13 — Live Demo (2 min)
- Show repo structure
- Run: `bash scripts/run_bandit.sh`
- Run: `python scripts/summarize.py`
- Open `results/summary.csv` and walk through a few rows

## Slide 14 — Limitations & Future Work (30 sec)
- Small sample size (24 samples, 6 tasks)
- Hand-written samples (future: use LLM API with fixed seed)
- Single tool (add Semgrep, CodeQL)
- Python only

## Slide 15 — Conclusion (30 sec)
- Prompt style matters for code security
- Always include security requirements in prompts
- Always run static analysis on generated code
- Neither alone is sufficient

## Slide 16 — References / Q&A
- Pearce et al. (2022), Sandoval et al. (2023)
- Bandit docs, MITRE CWE
- Repository link
