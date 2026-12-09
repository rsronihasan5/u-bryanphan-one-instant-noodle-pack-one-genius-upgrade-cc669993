#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text line (max 180 characters) to /output/entry.txt:
the single best real-world upgrade that turns a packet of instant noodles
into a restaurant-grade bowl.

The chosen upgrade is wok hei: tossing the drained noodles in a
smoking-hot oiled wok for thirty seconds so the edges char, then flooding
with broth. It is one concrete, kitchen-tested move a home cook can do
with a wok and oil, and it delivers heat, smoke, springy texture and a
whisper of fire in every slurp.
"""

import os
from pathlib import Path

ENTRY = (
    "Toss the drained noodles in a smoking-hot oiled wok for thirty seconds "
    "until the edges char, then flood with broth: smoky, springy strands "
    "with a whisper of fire in every slurp."
)


def main() -> None:
    # Self-check: the kit gates on one line of 1-180 characters.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, gate is 1-180"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
