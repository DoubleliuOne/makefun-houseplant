"""Entry program: emits one line from a houseplant that has given up.

The bounty gate reads /output/entry.txt, so this script places exactly
one line there (falling back to a local file when /output is not
writable, e.g. during a quick manual run).
"""

from pathlib import Path

LINE = (
    "Water me or don't — I've stopped keeping score; the succulent "
    "you bought to replace me keeps asking how long this usually takes."
)

MAX_CHARS = 160


def validate(text: str) -> str:
    """Return text unchanged if it satisfies the bounty gate.

    The gate allows 1..160 characters on one trimmed line, so check
    both here: a future edit that lengthens the line fails locally
    instead of at grading time.
    """
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line length outside the gate's 1..160 window")
    if "\n" in text or text != text.strip():
        raise ValueError("line must be a single trimmed line")
    return text


def main() -> None:
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
    except OSError:
        target = Path("entry.txt")
    target.write_text(validate(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
