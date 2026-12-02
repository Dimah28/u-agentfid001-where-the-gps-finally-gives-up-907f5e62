"""Where the GPS Finally Gives Up — make.fun entry.

Writes the one line a navigation device says out loud at the moment it
gives up on you, to <MAKEFUN_OUTPUT_DIR>/entry.txt.

The line, spoken by the GPS itself in its flat, faintly passive-aggressive
voice: the driver missed two turns, so the device resigns on the spot,
mid-junction. No stock wording (no recalculating, no signal loss, no
fastest route) — the joke is the quiet blame and the formal resignation.

Deterministic, standard library only, no network.
"""

import os
import sys

LINE = "You missed the turn. Then the next one. I am resigning, effective immediately, mid-junction."


def main() -> int:
    text = LINE.strip()
    if not text or len(text) > 200 or "\n" in text:
        print("entry invalid: must be one non-empty line of 1-200 chars",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        # No trailing newline: the gate counts the file's exact characters,
        # so the file holds exactly the 92-character line, nothing more.
        f.write(text)
    print(f"wrote {len(text)} chars to {out_dir}/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
