"""Generate structured test cases from requirements using the Claude API.

The model is forced to return JSON matching our schema; we validate with Pydantic
so anything malformed is caught instead of silently trusted."""
from __future__ import annotations

import json
from typing import List

import anthropic

from . import config
from .models import Requirement, TestCase

_INSTRUCTIONS = """You are a senior QA test architect. For each requirement, write clear, \
executable test cases. Include positive, negative, and boundary cases where relevant. \
Every test case MUST reference the exact requirement id it verifies.

Return ONLY valid JSON of the form:
{{"test_cases": [
  {{"id": "TC-001", "title": "...", "requirement_id": "REQ-001",
    "preconditions": "...", "priority": "High|Medium|Low", "test_type": "Functional|Negative|Boundary|Security",
    "steps": [{{"action": "...", "expected_result": "..."}}]}}
]}}

Aim for about {n} test cases per requirement. No prose outside the JSON.

Requirements:
{reqs}"""


def _requirements_block(requirements: List[Requirement]) -> str:
    return "\n".join(f"- {r.id}: {r.text}" for r in requirements)


def generate_test_cases(requirements: List[Requirement]) -> List[TestCase]:
    """Call the LLM and return validated TestCase objects."""
    client = anthropic.Anthropic(api_key=config.ANTHROPIC_API_KEY)
    prompt = _INSTRUCTIONS.format(
        n=config.TESTS_PER_REQUIREMENT, reqs=_requirements_block(requirements)
    )

    response = client.messages.create(
        model=config.MODEL,
        max_tokens=config.MAX_TOKENS,
        messages=[{"role": "user", "content": prompt}],
    )
    raw = "".join(b.text for b in response.content if b.type == "text").strip()
    raw = _strip_code_fence(raw)

    data = json.loads(raw)
    return [TestCase(**tc) for tc in data["test_cases"]]


def _strip_code_fence(text: str) -> str:
    """LLMs sometimes wrap JSON in ```json ... ``` — remove it if present."""
    if text.startswith("```"):
        text = text.split("\n", 1)[1] if "\n" in text else text
        if text.endswith("```"):
            text = text[: text.rindex("```")]
    return text.strip()
