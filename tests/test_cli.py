import json
import subprocess
import sys
from importlib.metadata import version
from pathlib import Path

import pytest

from python_cli_template import greet


def test_importable_api() -> None:
    assert greet(" Ada ") == "Hello, Ada!"
    with pytest.raises(ValueError, match="name must not be empty"):
        greet(" ")


def invoke(cwd: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "python_cli_template", *args],
        cwd=cwd,
        capture_output=True,
        check=False,
        text=True,
        timeout=10,
    )


def test_cli_formats(tmp_path: Path) -> None:
    plain = invoke(tmp_path, "Ada")
    structured = invoke(tmp_path, "--format", "json", "Ada")
    assert (plain.returncode, plain.stdout.strip(), plain.stderr) == (0, "Hello, Ada!", "")
    assert structured.returncode == 0
    assert json.loads(structured.stdout) == {"message": "Hello, Ada!"}


def test_cli_metadata_and_usage_error(tmp_path: Path) -> None:
    result = invoke(tmp_path, "--version")
    assert (result.returncode, result.stdout.strip()) == (0, version("python-cli-template"))
    invalid = invoke(tmp_path, "")
    assert invalid.returncode == 2
    assert invalid.stdout == ""
    assert "name must not be empty" in invalid.stderr
