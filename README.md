# 🧪 LLM Test-Case Generator

Turn software **requirements** into structured, executable **test cases** — and automatically build a **requirements-traceability matrix with coverage %**. An open-source, clean-room demonstration of the GenAI quality-engineering techniques I build in production.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Anthropic](https://img.shields.io/badge/Claude_API-D97757?logo=anthropic&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-E92063?logo=pydantic&logoColor=white)
![Tests](https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white)
![CI](https://github.com/santkumar333/llm-test-case-generator/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 🎯 Why this exists

In safety-critical software (automotive, aerospace) every requirement must be **traceable** to the tests that verify it — that's what standards like **ASPICE** and **DO-178B** demand, and it's traditionally slow, manual work. This project shows how an LLM can:

1. **Generate** positive / negative / boundary test cases from plain-language requirements,
2. **Trace** every test back to its requirement, and
3. **Report coverage** — flagging any requirement with no test, and any orphan test pointing at an unknown requirement.

> This mirrors the LLM requirements-traceability and test-generation work I lead at Mercedes-Benz R&D — rebuilt from scratch with **no proprietary code or data**.

## 🧠 How it works

```
requirements.json
       │
       ▼
┌────────────────────┐   structured JSON   ┌──────────────────────┐
│  Claude (generator)│ ──────────────────▶ │  Pydantic validation │
└────────────────────┘                     └──────────┬───────────┘
                                                       ▼
                                        ┌──────────────────────────┐
                                        │  Traceability engine      │
                                        │  matrix · coverage% · gaps│
                                        └──────────────┬───────────┘
                                                       ▼
                                            Markdown suite + RTM
```

The **generator** (`src/generator.py`) forces the model to emit JSON and validates it with Pydantic — malformed output is caught, never silently trusted. The **traceability engine** (`src/traceability.py`) is pure Python and fully unit-tested (no API key needed to test it).

## 🚀 Quickstart

```bash
git clone https://github.com/santkumar333/llm-test-case-generator.git
cd llm-test-case-generator
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # paste your ANTHROPIC_API_KEY

python cli.py examples/requirements.sample.json --out suite.md
```

You get a `suite.md` like:

```markdown
**Requirements:** 4  ·  **Test cases:** 12  ·  **Coverage:** 100%

## Requirements Traceability Matrix
| Requirement | Test Cases | Covered |
|---|---|---|
| REQ-001 — The user shall be able to log in... | TC-001, TC-002 | ✅ |
| REQ-002 — After 5 failed attempts... | TC-003, TC-004 | ✅ |
...
```

## ✅ Tests & CI

```bash
pytest        # traceability + schema validation, no API key required
```

Every push runs the suite on **Python 3.10 / 3.11 / 3.12** via **GitHub Actions** (`.github/workflows/ci.yml`).

## 🧩 Extending it

- Add fields to `TestCase` in `src/models.py` (e.g. automation status, test data).
- Swap the export in `src/export.py` for CSV / XRAY / Jira import format.
- Add an **LLM-as-judge** step that scores each generated test for clarity and completeness.

## 🗺️ Roadmap

- [ ] Export to Jira/XRAY and CSV
- [ ] LLM-as-judge quality scoring of generated tests
- [ ] Bi-directional traceability (requirement ⇄ test ⇄ defect)
- [ ] Coverage gate that fails CI if any requirement is untested

## 📄 License

MIT — see [LICENSE](LICENSE).

---

> Built by [Sant Kumar](https://github.com/santkumar333) — AI Test Automation Lead · GenAI Quality Engineering. Issues and PRs welcome.
