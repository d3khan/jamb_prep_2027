#!/usr/bin/env python3
"""Link checker for the offline JAMB 2027 HTML bundle.

Verifies:
  1. Every `file` listed in topics.js exists in jamb_textbook_bundle/topics/.
  2. Every href/src in topics/*.html resolves locally (relative to the topic
     file's directory) with no broken paths, no jamb_textbook_archive/
     cross-tree references, and no accidental external (http/https) URLs.

Usage: python build_system/check_links.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUNDLE = ROOT / "jamb_textbook_bundle"
TOPICS_DIR = BUNDLE / "topics"
TOPICS_JS = BUNDLE / "topics.js"

EXTERNAL_RE = re.compile(r"^https?://", re.I)
ARCHIVE_RE = re.compile(r"jamb_textbook_archive", re.I)
HREF_SRC_RE = re.compile(r'(?:href|src)\s*=\s*["\']([^"\']+)["\']', re.I)
TOPIC_FILE_RE = re.compile(r'"file"\s*:\s*"([^"\']+)["\']')

errors = []
checked = 0


def fail(msg):
    errors.append(msg)
    print("  ! " + msg)


# ---- 1. topics.js file existence ----
print("== topics.js file existence ==")
if not TOPICS_JS.exists():
    fail("topics.js missing: " + str(TOPICS_JS))
    sys.exit(1)

raw = TOPICS_JS.read_text(encoding="utf-8")
topic_files = re.findall(TOPIC_FILE_RE, raw)
print("  topics declared in topics.js:", len(topic_files))
for tf in topic_files:
    p = TOPICS_DIR / tf
    if not p.exists():
        fail("topics.js references missing file: " + tf)
    else:
        checked += 1
print("  resolved topic files:", checked)

# ---- 2. per-topic href/src resolution ----
print("\n== per-topic href / src resolution ==")
html_files = sorted(TOPICS_DIR.glob("*.html"))
print("  topic HTML files found:", len(html_files))

for html in html_files:
    base = html.parent
    text = html.read_text(encoding="utf-8")
    for m in HREF_SRC_RE.finditer(text):
        ref = m.group(1)
        # skip anchor-only and data URIs
        if ref.startswith("#") or ref.startswith("data:"):
            continue
        # strip fragment/query for existence check
        ref_path = ref.split("#")[0].split("?")[0]
        # external URL?
        if EXTERNAL_RE.match(ref_path):
            fail(f"{html.name}: external URL {ref_path}")
            continue
        # cross-tree archive reference?
        if ARCHIVE_RE.search(ref_path):
            fail(f"{html.name}: cross-tree archive reference {ref_path}")
            continue
        target = (base / ref_path).resolve()
        if not target.exists():
            fail(f"{html.name}: unresolved {ref} -> {target}")
        else:
            checked += 1

print("\n== summary ==")
print("  total local refs resolved/checked:", checked)
if errors:
    print("  ERRORS:", len(errors))
    for e in errors:
        print("  - " + e)
    sys.exit(1)
print("  ALL LINKS OK")
