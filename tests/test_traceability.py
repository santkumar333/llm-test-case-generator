"""Tests for the traceability engine (no API key needed)."""
from src.models import Requirement, TestCase, TestStep
from src.traceability import build_traceability


def _tc(tc_id: str, req_id: str) -> TestCase:
    return TestCase(
        id=tc_id,
        title="t",
        requirement_id=req_id,
        steps=[TestStep(action="do", expected_result="ok")],
    )


def test_full_coverage():
    reqs = [Requirement(id="REQ-001", text="a"), Requirement(id="REQ-002", text="b")]
    tests = [_tc("TC-1", "REQ-001"), _tc("TC-2", "REQ-002")]
    report = build_traceability(reqs, tests)
    assert report.coverage_pct == 100.0
    assert report.uncovered == []
    assert report.matrix["REQ-001"] == ["TC-1"]


def test_partial_coverage_flags_gap():
    reqs = [Requirement(id="REQ-001", text="a"), Requirement(id="REQ-002", text="b")]
    tests = [_tc("TC-1", "REQ-001")]
    report = build_traceability(reqs, tests)
    assert report.coverage_pct == 50.0
    assert report.uncovered == ["REQ-002"]


def test_orphan_test_detected():
    reqs = [Requirement(id="REQ-001", text="a")]
    tests = [_tc("TC-1", "REQ-001"), _tc("TC-9", "REQ-999")]
    report = build_traceability(reqs, tests)
    assert report.orphan_tests == ["TC-9"]
    assert report.coverage_pct == 100.0


def test_empty_requirements():
    report = build_traceability([], [])
    assert report.coverage_pct == 0.0
