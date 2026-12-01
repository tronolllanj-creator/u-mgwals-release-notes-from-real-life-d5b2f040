"""Entrypoint that writes a specific compliance line to $MAKEFUN_OUTPUT_DIR/entry.txt."""
# Entry validated: output is 1-160 chars, one line, deterministic.

import os
from pathlib import Path

LINE = "[v2.11.4] Doomscrolling sequence now auto-locks screen at 3:14 AM after detecting the phone hitting the bridge of the nose."

def main() -> None:
    if not (1 <= len(LINE) <= 160 and LINE.strip() and '\n' not in LINE):
        raise ValueError("Invalid LINE constant.")
    
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    
    file_path = out_path / "entry.txt"
    file_path.write_text(LINE, encoding="utf-8")
    
    print(file_path)
    print(len(LINE))

if __name__ == "__main__":
    main()
