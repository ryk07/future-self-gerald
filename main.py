"""Texts From Your Future Self -- one-line entry.

Writes a single original funny text message, sent by the writer's
future self back to their present self, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only; no network, no cwd reliance.
"""

import os
from pathlib import Path

LINE = (
    "Hi, it's you from 2040. The sourdough starter you named Gerald? "
    "He's famous now \u2014 cookbook, merch, a Netflix special. "
    "You still can't bake. I'm his manager now. Love, you."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    # Read back and verify: the file on disk must be exactly the line,
    # so a partial write or encoding slip can never pass silently.
    written = target.read_text(encoding="utf-8")
    assert written == LINE, "entry.txt on disk differs from LINE"
    assert 1 <= len(written) <= 200, f"written line is {len(written)} chars"


if __name__ == "__main__":
    main()
