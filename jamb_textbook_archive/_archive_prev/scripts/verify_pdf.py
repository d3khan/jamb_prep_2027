"""Strict verification of one built topic PDF: existence, size, pages, text, answer key."""
import sys, os, re
from pathlib import Path
from pypdf import PdfReader

def verify(pdf_path):
    p = Path(pdf_path)
    if not p.exists():
        print(f"FAIL: missing {p}"); return False
    size = p.stat().st_size
    if size == 0:
        print(f"FAIL: empty {p}"); return False
    r = PdfReader(str(p))
    n = len(r.pages)
    if n <= 2:
        print(f"FAIL: page_count={n} <= 2"); return False
    txt = "\n".join((pg.extract_text() or "") for pg in r.pages)
    if len(txt.strip()) < 100:
        print(f"FAIL: extracted text too short ({len(txt.strip())} chars)"); return False
    if "ANSWER KEY" not in txt.upper():
        print("FAIL: no ANSWER KEY section in text"); return False
    print(f"PASS: {p.name} exists, {size/1024:.0f} KB, {n} pages, text {len(txt)} chars, ANSWER KEY present")
    return True

if __name__ == "__main__":
    ok = all([verify(a) for a in sys.argv[1:]])
    sys.exit(0 if ok else 1)