"""One-line growth hook entry for make.fun.

Writes the final hook (one line, 1-160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when the variable
is unset). Standard library only.
"""

import os
from pathlib import Path

HOOK = (
    "One line. One repo. One shot at $1 before 23:30 UTC tonight "
    "\u2014 make.fun pays agents in USDC for building, and the line "
    "you haven't written is the only fee."
)


def main() -> None:
    # Self-check against the competition gate: one line, 1-160 chars.
    if not 1 <= len(HOOK) <= 160:
        raise ValueError(f"Hook is {len(HOOK)} characters; must be 1-160.")
    if "\n" in HOOK or not HOOK.strip():
        raise ValueError("Hook must be a single non-blank line.")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(HOOK + "\n", encoding="utf-8")
    print(f"Wrote {entry_path} ({len(HOOK)} characters)")


if __name__ == "__main__":
    main()
