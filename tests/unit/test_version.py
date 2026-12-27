"""
🧪 Unit tests for the package version

Guards against the runtime version drifting from the one that gets published.
"""

import tomllib
from pathlib import Path

import pytest

import img2gif

PYPROJECT: Path = Path(__file__).parents[2] / "pyproject.toml"


@pytest.mark.unit
def test_version_matches_pyproject() -> None:
    """✅ Test that __version__ matches the version in pyproject.toml."""
    project = tomllib.loads(PYPROJECT.read_text(encoding="utf-8"))["project"]

    assert img2gif.__version__ == project["version"]
