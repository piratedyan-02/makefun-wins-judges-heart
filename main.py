#!/usr/bin/env python3
"""The One Line That Wins the Judge's Heart entry: writes one text to /output/entry.txt (gate: 1-200 UTF-8 chars)."""
import os

TEXT = 'You just read this line twice — once to judge it, once because it made you smile. That is the whole trick, and it worked.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT.strip() + "\n"
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside gate"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
