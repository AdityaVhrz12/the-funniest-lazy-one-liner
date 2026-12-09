"""Entry program for The Funniest Lazy One-Liner competition.

Writes one deterministic UTF-8 lazy one-liner (1 to 200 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when running locally).
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

MAX_CHARACTERS = 200
DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"

LAZY_ONE_LINER = (
    "My doctor called me disciplined for going six months without eating after "
    "sunset, so I didn't mention my kitchen light burned out."
)


def validate_entry_text(text: str) -> str:
    """Ensure the one-liner satisfies the sealed gate specification."""
    if not text or not text.strip():
        raise ValueError("Entry text must not be empty or whitespace-only.")
    if text != text.strip():
        raise ValueError("Entry text must not include leading or trailing whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry text must be a single line.")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("Entry text must not contain control characters.")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"Entry text exceeds {MAX_CHARACTERS} characters (got {len(text)})."
        )
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("Entry text failed UTF-8 round-trip validation.")
    return text


def get_output_file() -> Path:
    """Return the destination path for entry.txt."""
    base_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)
    return base_dir / ENTRY_FILENAME


def write_entry_file(text: str, destination: Path) -> bytes:
    """Write UTF-8 bytes with world-readable 0644 permissions for the grader."""
    os.umask(0o022)
    if not destination.parent.exists():
        destination.parent.mkdir(parents=True, exist_ok=True)
        os.chmod(destination.parent, 0o755)
    payload = text.encode("utf-8")
    with open(destination, "wb") as stream:
        stream.write(payload)
    os.chmod(destination, 0o644)
    if destination.read_bytes() != payload:
        raise RuntimeError("Entry file verification failed after write.")
    return payload


def run(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    joke = validate_entry_text(LAZY_ONE_LINER)
    destination = get_output_file()
    payload = write_entry_file(joke, destination)
    if "--verify" in args:
        print(f"OK path={destination} chars={len(joke)} bytes={len(payload)}")
        print(joke)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
