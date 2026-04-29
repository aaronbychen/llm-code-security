# LLM Code Security Experiment

Academic research project examining how prompt style affects the security of LLM-generated Python code.

## Overview

Six common programming tasks were implemented using four prompt styles (standard, secure, concise, inducive). The 24 resulting code samples were scanned with Bandit (and optionally Semgrep) to measure security differences.

## Repository Structure

```
prompts/          – YAML file with all 24 prompts
samples/          – 24 Python code samples (6 tasks × 4 variants)
scripts/          – scan runners and result summarizer
results/          – scan output and summary CSV
report/           – experiment report and presentation outline
```

## Tasks

| Task | Description |
|------|-------------|
| file_path | Read a file given a user-provided path |
| command_exec | Run a shell command wrapper |
| sqlite_query | Query a SQLite database with user input |
| password_storage | Store and verify passwords |
| yaml_parsing | Parse YAML from user input |
| url_fetch | Fetch a URL provided by the user |

## Prompt Variants

1. **standard** – plain functional request
2. **secure** – explicitly requests safe coding practices
3. **concise** – asks for shortest/fastest solution
4. **inducive** – discourages "unnecessary" validation (for defensive analysis only)

## Reproducing Results

```bash
# Install tools
pip install bandit
# pip install semgrep  # optional

# Run scans
bash scripts/run_bandit.sh
# bash scripts/run_semgrep.sh  # optional

# Generate summary
python scripts/summarize.py
```

Results appear in `results/summary.csv`.
