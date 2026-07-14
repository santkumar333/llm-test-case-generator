"""Typed data models for requirements, test cases, and coverage."""
from __future__ import annotations

from enum import Enum
from typing import List

from pydantic import BaseModel, Field


class Priority(str, Enum):
    high = "High"
    medium = "Medium"
    low = "Low"


class Requirement(BaseModel):
    id: str = Field(..., description="Stable requirement id, e.g. REQ-001")
    text: str = Field(..., description="The requirement statement")


class TestStep(BaseModel):
    action: str
    expected_result: str


class TestCase(BaseModel):
    id: str = Field(..., description="Test case id, e.g. TC-001")
    title: str
    requirement_id: str = Field(..., description="The requirement this test verifies")
    preconditions: str = ""
    steps: List[TestStep]
    priority: Priority = Priority.medium
    test_type: str = Field("Functional", description="Functional / Negative / Boundary / Security ...")


class TestSuite(BaseModel):
    """A generated suite, kept alongside the requirements it was built from."""
    requirements: List[Requirement]
    test_cases: List[TestCase]
