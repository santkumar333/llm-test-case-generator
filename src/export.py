"""Render generated test cases and the traceability matrix as Markdown."""
from __future__ import annotations

from typing import List

from .models import Requirement, TestCase
from .traceability import CoverageReport


def to_markdown(
    requirements: List[Requirement],
    test_cases: List[TestCase],
    report: CoverageReport,
) -> str:
    lines: List[str] = ["# Generated Test Suite\n"]

    lines.append(f"**Requirements:** {len(requirements)}  ·  "
                 f"**Test cases:** {len(test_cases)}  ·  "
                 f"**Coverage:** {report.coverage_pct}%\n")

    # --- Traceability matrix ---
    lines.append("## Requirements Traceability Matrix\n")
    lines.append("| Requirement | Test Cases | Covered |")
    lines.append("|---|---|---|")
    req_text = {r.id: r.text for r in requirements}
    for rid, tcs in report.matrix.items():
        covered = "✅" if tcs else "❌"
        lines.append(f"| **{rid}** — {req_text.get(rid, '')} | {', '.join(tcs) or '—'} | {covered} |")
    if report.uncovered:
        lines.append(f"\n> ⚠️ Uncovered requirements: {', '.join(report.uncovered)}")
    if report.orphan_tests:
        lines.append(f"\n> ⚠️ Orphan tests (unknown requirement): {', '.join(report.orphan_tests)}")

    # --- Test cases ---
    lines.append("\n## Test Cases\n")
    for tc in test_cases:
        lines.append(f"### {tc.id} — {tc.title}")
        lines.append(f"- **Verifies:** {tc.requirement_id}  ·  **Priority:** {tc.priority.value}  ·  **Type:** {tc.test_type}")
        if tc.preconditions:
            lines.append(f"- **Preconditions:** {tc.preconditions}")
        lines.append("\n| # | Action | Expected result |")
        lines.append("|---|---|---|")
        for i, step in enumerate(tc.steps, 1):
            lines.append(f"| {i} | {step.action} | {step.expected_result} |")
        lines.append("")

    return "\n".join(lines)
