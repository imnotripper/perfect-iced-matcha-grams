#!/usr/bin/env python3
"""Write the iced matcha latte entry to /output/entry.txt (stdlib only)."""
import os
from pathlib import Path

# Ratios: 4g matcha : 60g water (1:15) : 180g milk : 12g honey, 120g ice.
# 75°C water (not boiling) keeps ceremonial matcha sweet, not bitter.
ENTRY = (
    "Iced matcha latte in grams — ceremonial matcha 4g, water 60g, milk 180g, "
    "honey 12g, ice 120g. Sift matcha, add 75°C water, whisk in fast M strokes "
    "20 seconds to a glossy foam; stir in honey. Pour milk over ice, then "
    "matcha slowly over the top for clean layers; stir to drink. "
    "Tip: 75°C, not boiling, keeps it sweet, not bitter."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 500 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 500, f"entry is {len(ENTRY)} chars, gate is 1-500"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")
    # Round-trip verify: bytes on disk decode to exactly ENTRY.
    assert path.read_text(encoding="utf-8") == ENTRY
    print(f"wrote {path} ({len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
