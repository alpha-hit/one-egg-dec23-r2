#!/usr/bin/env python3
"""Checks: entry.txt is one plain-text line under 180 chars, no URL/hashtag."""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        subprocess.run([sys.executable, str(HERE / "main.py")], check=True, env=env)
        text = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
    assert "\n" not in text.strip(), "entry must be a single line"
    assert 1 <= len(text) < 180, len(text)
    assert "http" not in text and "#" not in text
    assert "one egg" in text
    print(f"ok: {len(text)} chars, single plain-text line: {text}")


if __name__ == "__main__":
    main()
