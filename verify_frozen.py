"""Verify checksums listed in FROZEN.sha256 using only Python's standard library."""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "FROZEN.sha256"


def main() -> int:
    if not MANIFEST.is_file():
        print("FAIL: FROZEN.sha256 not found")
        return 1

    errors: list[str] = []
    checked = 0
    for line_no, raw in enumerate(MANIFEST.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        try:
            expected, relative = line.split(None, 1)
        except ValueError:
            errors.append(f"line {line_no}: expected '<sha256>  <relative-path>'")
            continue

        relative = relative.strip().lstrip("*")
        path = (ROOT / relative).resolve()
        if ROOT not in path.parents:
            errors.append(f"line {line_no}: path escapes repository: {relative}")
            continue
        if not path.is_file():
            errors.append(f"missing: {relative}")
            continue

        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        checked += 1
        if actual.lower() != expected.lower():
            errors.append(f"hash mismatch: {relative}")

    if errors:
        print("FROZEN verification failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"FROZEN verification passed ({checked} files).")
    return 0


if __name__ == "__main__":
    sys.exit(main())