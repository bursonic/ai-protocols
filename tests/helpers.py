"""Shared test helpers (import as ``from helpers import ...`` with pytest pythonpath)."""

from __future__ import annotations


def minimal_cursor_mdc(*, description: str = "fixture", body: str = "x\n") -> str:
    """Valid Cursor `.mdc` for rule emit tests (description + alwaysApply)."""
    return f"---\ndescription: {description}\nalwaysApply: true\n---\n{body}"
