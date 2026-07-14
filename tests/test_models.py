"""Schema/validation tests for the data models."""
import pytest
from pydantic import ValidationError

from src.models import Priority, Requirement, TestCase, TestStep


def test_testcase_roundtrips():
    tc = TestCase(
        id="TC-001",
        title="Valid login",
        requirement_id="REQ-001",
        priority=Priority.high,
        steps=[TestStep(action="enter creds", expected_result="logged in")],
    )
    assert tc.priority == Priority.high
    assert tc.steps[0].action == "enter creds"


def test_requirement_requires_id():
    with pytest.raises(ValidationError):
        Requirement(text="missing id")


def test_invalid_priority_rejected():
    with pytest.raises(ValidationError):
        TestCase(
            id="TC-002",
            title="x",
            requirement_id="REQ-001",
            priority="Critical",  # not a valid Priority
            steps=[TestStep(action="a", expected_result="b")],
        )
