"""Every example must be listed in examples/README.md, and only examples that exist.

The index is how a reader finds an example. Five runnable files were missing from it, one
of them the only example for the Google ADK adapter, and nothing noticed.
"""

from __future__ import annotations

import re
from pathlib import Path

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"
INDEX = (EXAMPLES / "README.md").read_text(encoding="utf-8")


def _linked_scripts() -> set[str]:
    """The scripts that have a table row: | [`name.py`](name.py) | ... |"""
    return {
        target
        for label, target in re.findall(r"^\| \[`([^`]+\.py)`\]\(([^)]+)\) \|", INDEX, re.M)
        if label == target
    }


def test_every_example_is_listed() -> None:
    missing = {path.name for path in EXAMPLES.glob("*.py")} - _linked_scripts()
    assert not missing, f"add a row to examples/README.md for: {sorted(missing)}"


def test_no_row_points_at_a_removed_example() -> None:
    stale = {name for name in _linked_scripts() if not (EXAMPLES / name).is_file()}
    assert not stale, f"examples/README.md lists files that do not exist: {sorted(stale)}"


def test_repository_links_name_the_real_owner() -> None:
    owners = set(re.findall(r"github\.com/([^/]+)/agent-airlock", INDEX))
    assert owners <= {"sattyamjjain"}
