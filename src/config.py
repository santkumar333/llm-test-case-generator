"""Configuration."""
import os

from dotenv import load_dotenv

load_dotenv()

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
MODEL = os.getenv("LLM_MODEL", "claude-sonnet-5")
MAX_TOKENS = 4096
# How many test cases to aim for per requirement (the model may adjust for coverage).
TESTS_PER_REQUIREMENT = int(os.getenv("TESTS_PER_REQUIREMENT", 3))
