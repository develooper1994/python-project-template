"""The importable API of the example package."""

from __future__ import annotations


def greet(name: str) -> str:
    """Return a greeting, refusing an empty or whitespace-only name."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("name must not be empty")
    return f"Hello, {clean_name}!"
