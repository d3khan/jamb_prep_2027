#!/usr/bin/env python3
"""Validate the offline JAMB 2027 HTML bundle.

Checks every topic HTML file in jamb_textbook_bundle/topics/:
  - closes cleanly with </html>
  - includes src="../app.js" and src="../topics.js"
  - compares topics.js entries against files on disk (manifest check)
  - figure density: math/phys need >= 5 figures; cs/eng need >= 2 figures (warning)
  - any id="mini-check-N" container is backed by a JAMB.mcq(...) call

Usage: python build_system/validate_bundle.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUNDLE = ROOT / "jamb_textbook_bundle"
TOPICS = BUNDLE / "topics"

errors, warnings = [], []


def load_topics_js():
    raw = (BUNDLE / "topics.js").read_text(encoding="utf-8")
    m = re.search(r"window\.JAMB_TOPICS\s*=\s*(\[.*\])\s*;\s*$", raw, re.S)
    if not m:
        errors.append("topics.js: could not extract JAMB_TOPICS array")
        return []
    try:
        return json.loads(m.group(1))
    except json.JSONDecodeError as e:
        errors.append("topics.js: invalid JSON — " + str(e))
        return []


def check_topic_manifest(entries):
    listed = {e["file"] for e in entries}
    on_disk = {p.name for p in TOPICS.glob("*.html")}
    for f in sorted(listed - on_disk):
        errors.append("topics.js lists " + f + " but file is missing")
    for f in sorted(on_disk - listed):
        warnings.append(f + " exists but is not in topics.js")


def check_topic_structure(path: Path):
    text = path.read_text(encoding="utf-8", errors="replace")
    name = path.name
    if "</html>" not in text:
        errors.append(name + ": missing </html> — likely truncated")
    if 'src="../app.js"' not in text:
        errors.append(name + ": missing app.js script")
    if 'src="../topics.js"' not in text:
        errors.append(name + ": missing topics.js script")
    if 'id="mini-check-1"' in text and "JAMB.mcq" not in text:
        errors.append(name + ": mini-check container but no JAMB.mcq call")


def check_figure_density(path: Path):
    name = path.name
    text = path.read_text(encoding="utf-8", errors="replace")
    figs = len(re.findall(r"<figure\b", text))
    if name.startswith(("math_", "phys_")) and figs < 5:
        errors.append(name + ": only " + str(figs) + " figures (need >= 5)")
    elif name.startswith(("cs_", "eng_")) and figs < 2:
        warnings.append(name + ": only " + str(figs) + " figures (need >= 2)")


def main():
    entries = load_topics_js()
    check_topic_manifest(entries)
    for p in sorted(TOPICS.glob("*.html")):
        check_topic_structure(p)
        check_figure_density(p)
    for w in warnings:
        print("WARN:", w)
    for e in errors:
        print("ERROR:", e)
    print("\n" + str(len(errors)) + " errors, " + str(len(warnings)) + " warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
