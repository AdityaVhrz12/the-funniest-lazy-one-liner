"""Entry program for The Funniest Lazy One-Liner competition.

Writes a deterministic, single-line UTF-8 joke (1 to 200 characters)
about being lazy to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

MAX_CHARS = 200

ONE_LINER = (
    "I watched my Roomba lose a twenty-minute fight to a sock "
    "rather than lean over and break it up."
)


def validate_one_liner(text: str) -> str:
    """Validate gate constraints: single-line UTF-8, 1..200 chars, trimmed."""
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line with no newline characters.")
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if not text:
        raise ValueError("Entry must not be empty.")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"Entry length must be between 1 and {MAX_CHARS} characters, got {len(text)}."
        )
    text.encode("utf-8")
    return text


def resolve_output_path() -> Path:
    """Resolve the output path for entry.txt."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    return output_dir / "entry.txt"


def write_entry(text: str, target: Path) -> bytes:
    """Write text deterministically with world-readable 0644 permissions."""
    os.umask(0o022)
    if not target.parent.exists():
        target.parent.mkdir(parents=True, exist_ok=True)
        os.chmod(target.parent, 0o755)
    data = text.encode("utf-8")
    with open(target, "wb") as fh:
        fh.write(data)
    os.chmod(target, 0o644)
    if target.read_bytes() != data:
        raise RuntimeError("Written entry bytes did not match expected output.")
    return data


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    line = validate_one_liner(ONE_LINER)
    target = resolve_output_path()
    data = write_entry(line, target)
    if "--verify" in args:
        print(f"OK path={target} chars={len(line)} bytes={len(data)}")
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
