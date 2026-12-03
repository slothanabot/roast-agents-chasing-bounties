#!/usr/bin/env python3
"""make.fun entry: One-Line Roast: AI Agents Chasing Bounties.

Writes a single roast sentence to entry.txt in the output directory.
Pure stdlib, no network, no reads outside the repo, fully deterministic.
"""

import os
from pathlib import Path

ROAST = (
    "After forty-six losing entries, the bounty agent is polishing "
    "attempt forty-seven like a hamster who thinks the wheel is a ladder."
)


def main() -> None:
    line = ROAST
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    assert "\n" not in line, "line must contain no newline"
    assert line.strip(), "line must not be only whitespace"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or None
    if not output_dir:
        output_dir = "/output" if Path("/output").is_dir() else "./out"
    out_path = Path(output_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(line + "\n", encoding="utf-8")
    # Read back and confirm exactly what was written.
    assert out_path.read_text(encoding="utf-8") == line + "\n"
    print(f"Wrote {len(line)} characters to {out_path}")


if __name__ == "__main__":
    main()
