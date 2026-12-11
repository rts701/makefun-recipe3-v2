#!/usr/bin/env python3
"""make.fun entry: a 3-ingredient home recipe that tastes expensive.

The program carries one line — sardines whipped into butter with lemon
zest, chilled and spread on toast like caviar butter — from this file
to entry.txt, where the harness reads it.
"""
import os
from pathlib import Path

# The recipe: a tin of sardines mashed into softened butter with lemon
# zest, chilled until firm, then spread thick on toast — briny and
# silky enough to pass for caviar butter at a fraction of the price.
LINE = "Mash a tin of sardines into softened butter with lemon zest, chill 20 minutes, spread thick on toast: briny, silky, tastes like caviar butter."


def serve_line(text, folder):
    """Save the line as folder/entry.txt with mode 0644."""
    # The bounty gate: one line, 1-160 characters, nothing but the recipe.
    assert 1 <= len(text) <= 160, "line must be 1-160 characters"
    assert text.strip(), "line must not be whitespace only"
    assert "\n" not in text, "line must be a single line"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    return target


def main():
    # The harness points MAKEFUN_OUTPUT_DIR at /output; without it, the
    # recipe still lands in /output/entry.txt when run by hand.
    out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    serve_line(LINE, out_folder)


if __name__ == "__main__":
    main()
