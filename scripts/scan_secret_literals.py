#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SECRET_RE = re.compile(
    r"(?i)(api[_-]?key|access[_-]?token|refresh[_-]?token|auth[_-]?token|"
    r"bearer[_-]?token|secret|password|private[_-]?key)\s*[:=]\s*['\"]?[^'\"\s]{12,}"
)
PRIVATE_PATH_RE = re.compile(r"(/home/[A-Za-z0-9_.-]+/|/Users/[A-Za-z0-9_.-]+/)")
PRIVATE_NET_RE = re.compile(r"\b(10|192\.168|172\.(1[6-9]|2[0-9]|3[0-1]))\.\d{1,3}\.\d{1,3}\b")
PRIVATE_KEY_RE = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")

SKIP_PARTS = {".git", "__pycache__", ".pytest_cache"}


def iter_files(paths: list[Path]) -> list[Path]:
    result: list[Path] = []
    for path in paths:
        if path.is_dir():
            for child in path.rglob("*"):
                if child.is_file() and not (SKIP_PARTS & set(child.parts)):
                    result.append(child)
        elif path.is_file():
            result.append(path)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan this public template for obvious secrets.")
    parser.add_argument("paths", nargs="*", default=["."])
    args = parser.parse_args()

    findings: list[str] = []
    for path in iter_files([Path(item) for item in args.paths]):
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for idx, line in enumerate(text.splitlines(), start=1):
            if (
                SECRET_RE.search(line)
                or PRIVATE_PATH_RE.search(line)
                or PRIVATE_NET_RE.search(line)
                or PRIVATE_KEY_RE.search(line)
            ):
                rel = path.resolve().relative_to(ROOT)
                findings.append(f"{rel}:{idx}")

    if findings:
        for finding in findings:
            print(f"FAIL {finding}")
        return 1
    print("OK: no obvious secret literals detected.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
