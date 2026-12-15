"""Inspect the exact PDF identified by a SHA-256 handoff receipt."""

import argparse
import json
from pathlib import Path

from .core import inspect_pdf


def review(path: Path, expected: str) -> dict[str, object]:
    report = inspect_pdf(path)
    if not expected or report["sourceSha256"] != expected.lower():
        raise ValueError("This PDF differs from the reviewed copy")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("digest")
    args = parser.parse_args()
    print(json.dumps(review(args.pdf, args.digest), indent=2))
