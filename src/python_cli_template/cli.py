"""A CLI backed by the same API that importers use."""

from __future__ import annotations

import argparse
import json
from collections.abc import Sequence
from importlib.metadata import version

from python_cli_template import greet


def main(argv: Sequence[str] | None = None) -> int:
    """Parse arguments and emit a human-readable greeting or a JSON object."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="version", version=version("python-cli-template"))
    parser.add_argument("--format", choices=("text", "json"), default="text")
    parser.add_argument("name")
    args = parser.parse_args(argv)
    try:
        message = greet(args.name)
    except ValueError as error:
        parser.error(str(error))
    print(
        json.dumps({"message": message}, ensure_ascii=False)
        if args.format == "json"
        else message
    )
    return 0
