# synthetic-training-data-generator

> **Deduplicated, PII-Filtered Synthetic SFT Generator** — Part of Rayees Yousuf's AI Evaluation, Agentic AI & Software Engineering Portfolio.

[![Category](https://img.shields.io/badge/Category-Data%20Annotation%20and%20Dataset%20Engineering-0EA5E9?style=flat-square)](https://rayeesyousufgenai.github.io/rayees-ai-engineering-portfolio/)
[![Stack](https://img.shields.io/badge/Stack-Python-339933?style=flat-square)](#technology-stack)
[![Tests](https://img.shields.io/badge/Tests-1%2F1%20Passing-10B981?style=flat-square)](#testing)
[![License: MIT](https://img.shields.io/badge/License-MIT-F59E0B?style=flat-square)](LICENSE)

## 1. Problem & Relevance
Generates SFT records with SHA-256 deduplication, email/phone PII filtering, and explicit `annotation_source='synthetic_generated'` provenance.

**Who uses this:** Dataset engineers preparing instruction-tuning corpora.  
**Target Role Alignment:** `Dataset Engineer`

## 2. Key Features
- **Zero-Dependency Core:** Runs completely offline without paid API keys or external SaaS dependencies.
- **Deterministic & Reproducible:** Clear pass/fail criteria and structured JSON/dict outputs suitable for CI gates.
- **Automated Verification:** Includes unit/integration tests and GitHub Actions CI (`ci.yml`).
- **Transparent Provenance:** Built for reproducible evaluation and clearly separates synthetic fixtures from human-authored ground truth.

## 3. Architecture
```text
Input / Fixture  ──▶  Core Engine (src/synth_gen/__pycache__/generator.cpython-313.pyc, src/synth_gen/generator.py)  ──▶  Structured Output (Deduplicated SFT JSON records)
                             │
                             ▼
                    Automated Tests (tests/__pycache__/test_generator.cpython-313.pyc, tests/test_generator.py)
```

## 4. Technology Stack
- **Language / Runtime:** Python (Python 3.10+ Standard Library)
- **Testing:** `unittest` / `pytest`-compatible
- **CI/CD:** GitHub Actions (`.github/workflows/ci.yml`)

## 5. Installation & Quick Start
```bash
git clone https://github.com/RayeesYousufGenAi/synthetic-training-data-generator.git
cd synthetic-training-data-generator
```

### Usage
```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```
Expected output structure: `Deduplicated SFT JSON records`.

## 6. Testing
Run the full automated test suite locally:
```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```
Verified status: **1/1 tests passing** (`0` failures).

## 7. Known Limitations
- Uses deterministic baseline heuristics so benchmarks run offline and reproducibly without paid LLM inference costs.
- Should be paired with domain-expert human review when deploying to high-stakes production workflows.

## 8. Security & Privacy
- Never commit API keys, credentials, or confidential data; see [SECURITY.md](SECURITY.md).
- All included fixtures are synthetic or isolated educational test cases.

## 9. Roadmap
- Add optional live LLM/Ollama adapter alongside the deterministic baseline.
- Expand benchmark fixture coverage and export HTML/Markdown summary reports.

## 10. License & Maintainer
- **License:** [MIT](LICENSE)
- **Maintainer:** **Rayees Yousuf** — [GitHub](https://github.com/RayeesYousufGenAi) • [LinkedIn](https://linkedin.com/in/rayeesyousuf) • [Portfolio](https://rayeesyousuf.is-a.dev)
- *Disclosure:* Engineered with AI-assisted development workflows and verified via automated test execution.
