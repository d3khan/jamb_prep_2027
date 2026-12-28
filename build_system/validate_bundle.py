#!/usr/bin/env python3
"""Validate the offline JAMB 2027 HTML bundle.

Checks every topic HTML file in jamb_textbook_bundle/topics/:
  - closes cleanly with </html>
  - includes <script src="../topics.js">
  - includes <script src="../app.js">
  - any #mini-check-N container is backed by a JAMB.mcq(...) call
  - inline <script> widget blocks are balanced / present where data-widget used

Usage: python build_system/validate_bundle.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUNDLE = ROOT / "jamb_textbook_bundle"
TOPICS_DIR = BUNDLE / "topics"
TOPICS_JS = BUNDLE / "topics.js"

errors = []
warns = []


def add(level, msg):
    if level == "error":
        errors.append(msg)
        print("  [ERROR] " + msg)
    else:
        warns.append(msg)
        print("  [WARN]  " + msg)


def load_topics_js():
    raw = TOPICS_JS.read_text(encoding="utf-8")
    m = re.search(r"window\.JAMB_TOPICS\s*=\s*(\[.*?\])\s*;\s*$", raw, re.S)
    if not m:
        add("error", "topics.js does not define window.JAMB_TOPICS")
        return []
    try:
        return json.loads(m.group(1))
    except Exception as e:
        add("error", "topics.js JAMB_TOPICS not valid JSON: " + str(e))
        return []


def main():
    topics = load_topics_js()
    topic_files = {t["file"] for t in topics}
    actual_files = {p.name for p in TOPICS_DIR.glob("*.html")}

    # files in topics.js missing from disk
    for f in sorted(topic_files - actual_files):
        add("error", "topics.js lists missing file: " + f)
    # files on disk not in topics.js
    for f in sorted(actual_files - topic_files):
        add("error", "file on disk not in topics.js: " + f)

    print("\n== validating %d topic HTML files ==" % len(actual_files))
    for f in sorted(actual_files):
        p = TOPICS_DIR / f
        text = p.read_text(encoding="utf-8")

        # 1. closes cleanly
        if not text.rstrip().endswith("</html>"):
            add("error", f + ": missing closing </html> tag")

        # 2. script footer
        if '<script src="../topics.js">' not in text:
            add("error", f + ": missing <script src=\"../topics.js\">")
        if '<script src="../app.js">' not in text:
            add("error", f + ": missing <script src=\"../app.js\">")

        # 3. mini-check containers backed by JAMB.mcq
        for m in re.finditer(r'id="mini-check-(\d+)"', text):
            n = m.group(1)
            if 'JAMB.mcq("mini-check-' + n + '",' not in text:
                add("warn", f + ": #mini-check-" + n + " has no JAMB.mcq() call")

        # 4. data-widget elements require widgets.js loaded
        if 'data-widget' in text and '<script src="../app.js">' not in text:
            add("warn", f + ": uses data-widget but no app.js (widgets.js runtime)")

    print("\n== summary ==")
    print("  topics.js entries:", len(topics))
    print("  topic HTML files:", len(actual_files))
    print("  errors:", len(errors), " warnings:", len(warns))
    if errors:
        print("  VALIDATION FAILED")
        sys.exit(1)
    print("  VALIDATION OK")


if __name__ == "__main__":
    main()
