#!/usr/bin/env python3
"""C: The Machine's Language — Season 1 build script.

Usage:
    python3 build.py               # docs/index.html (English) and docs/tr/index.html (Turkish)
    python3 build.py --gcc         # also compiles the game's C code with gcc

The docs/ folder can be published directly with GitHub Pages.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(ROOT, "docs")
ENGINE = os.path.join(ROOT, "game", "engine")


def build(lang, output):
    args = [sys.executable, os.path.join(ENGINE, "build.py"), "--lang", lang, "-o", output]
    if "--gcc" in sys.argv:
        args.append("--gcc")
    print(f"\n== lang={lang} -> {os.path.relpath(output, ROOT)}")
    if subprocess.run(args, cwd=ENGINE).returncode:
        sys.exit(f"Build stopped: {lang}")


def main():
    os.makedirs(os.path.join(DOCS, "tr"), exist_ok=True)
    build("en", os.path.join(DOCS, "index.html"))
    build("tr", os.path.join(DOCS, "tr", "index.html"))
    print("\nDone: docs/index.html (English), docs/tr/index.html (Turkish)")


if __name__ == "__main__":
    main()
