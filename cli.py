"""Generate test cases + a traceability matrix from a requirements JSON file.

Usage:
    python cli.py examples/requirements.sample.json --out suite.md
"""
import argparse
import json
import sys

from src import (
    Requirement,
    build_traceability,
    generate_test_cases,
    to_markdown,
)
from src import config


def load_requirements(path: str) -> list[Requirement]:
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    return [Requirement(**r) for r in data["requirements"]]


def main() -> None:
    parser = argparse.ArgumentParser(description="LLM test-case generator with traceability")
    parser.add_argument("requirements", help="Path to a requirements JSON file")
    parser.add_argument("--out", default="suite.md", help="Markdown output path")
    args = parser.parse_args()

    if not config.ANTHROPIC_API_KEY:
        sys.exit("Set ANTHROPIC_API_KEY in your .env first.")

    requirements = load_requirements(args.requirements)
    print(f"Generating test cases for {len(requirements)} requirements...")

    test_cases = generate_test_cases(requirements)
    report = build_traceability(requirements, test_cases)

    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write(to_markdown(requirements, test_cases, report))

    print(f"✅ {len(test_cases)} test cases · coverage {report.coverage_pct}% · written to {args.out}")
    if report.uncovered:
        print(f"⚠️  Uncovered requirements: {', '.join(report.uncovered)}")


if __name__ == "__main__":
    main()
