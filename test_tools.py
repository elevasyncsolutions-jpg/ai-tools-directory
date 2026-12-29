"""Tests for the MOOU AI tool directory entry.

These tests verify that the tool suggested in issue #8 (MOOU AI) is present in
the directory with all required fields from the issue template.
"""

import json
import os

REPO_ROOT = os.path.dirname(os.path.abspath(__file__))
TOOL_PATH = os.path.join(REPO_ROOT, "tools", "moou-ai.json")


def test_moou_ai_tool_file_exists():
    """The MOOU AI tool entry file must exist."""
    assert os.path.isfile(TOOL_PATH), f"Missing tool entry: {TOOL_PATH}"


def test_moou_ai_tool_is_valid_json():
    """The tool entry must be parseable JSON."""
    with open(TOOL_PATH, "r", encoding="utf-8") as fh:
        data = json.load(fh)
    assert isinstance(data, dict)


def test_moou_ai_required_fields():
    """All required fields from the issue template must be present and non-empty."""
    with open(TOOL_PATH, "r", encoding="utf-8") as fh:
        data = json.load(fh)

    required = [
        "name",
        "url",
        "description",
        "pricing",
        "category",
        "subcategory",
    ]
    for field in required:
        assert field in data, f"Missing required field: {field}"
        assert data[field], f"Required field is empty: {field}"


def test_moou_ai_matches_issue():
    """The entry must match the MOOU AI tool from issue #8."""
    with open(TOOL_PATH, "r", encoding="utf-8") as fh:
        data = json.load(fh)

    assert data["name"] == "MOOU AI (魔偶 AI)"
    assert data["url"] == "https://www.moouai.com/"
    assert "short-drama" in data["description"].lower() or "video" in data["description"].lower()
    assert "credit" in data["pricing"].lower()
    assert data["category"] == "Other"
    assert data["subcategory"] == "AI Video & Storyboarding"
    assert data.get("issue") == 8
