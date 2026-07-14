"""Build a requirements-traceability matrix and coverage report from generated
test cases. Pure Python — no LLM, fully unit-tested."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

from .models import Requirement, TestCase


@dataclass
class CoverageReport:
    matrix: Dict[str, List[str]]        # requirement_id -> [test case ids]
    uncovered: List[str]                # requirement ids with no test case
    orphan_tests: List[str]             # test cases pointing at unknown requirements
    coverage_pct: float                 # % of requirements with >=1 test case


def build_traceability(
    requirements: List[Requirement], test_cases: List[TestCase]
) -> CoverageReport:
    req_ids = {r.id for r in requirements}
    matrix: Dict[str, List[str]] = {r.id: [] for r in requirements}
    orphans: List[str] = []

    for tc in test_cases:
        if tc.requirement_id in matrix:
            matrix[tc.requirement_id].append(tc.id)
        else:
            orphans.append(tc.id)

    uncovered = [rid for rid, tcs in matrix.items() if not tcs]
    covered = len(req_ids) - len(uncovered)
    pct = round(100.0 * covered / len(req_ids), 1) if req_ids else 0.0

    return CoverageReport(
        matrix=matrix, uncovered=uncovered, orphan_tests=orphans, coverage_pct=pct
    )
