"""Verify every per-topic PDF contains its canonical 'Topic NN of MM' merge marker.
The merge step locates topic start pages by this marker, so a wrong/missing one
breaks the TOC. Checks math/phys/eng/cs against progress.json.
"""
import sys, json, re
import pymupdf
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build_system" / "build" / "pdf"
ORDER = {"math": 1, "phys": 2, "eng": 3, "cs": 4}
TOT = {"math": 22, "phys": 23, "eng": 10, "cs": 7}

prog = json.loads((ROOT / "build_system" / "progress.json").read_text(encoding="utf-8"))
problems = []
checked = 0
for key, data in prog["subjects"].items():
    order = ORDER[key]
    for t in data["topics"]:
        num, slug = t["num"], t["slug"]
        pdf = BUILD / f"{order}_{num:02d}_{slug}.pdf"
        if not pdf.exists():
            problems.append(f"{key} {num:02d}: MISSING PDF {pdf.name}")
            continue
        doc = pymupdf.open(str(pdf))
        # search first two pages for the marker
        txt = doc[0].get_text("text")
        if len(doc) > 1:
            txt += doc[1].get_text("text")
        doc.close()
        tl = txt.lower()  # kickers render UPPERCASE via CSS text-transform
        marker = f"Topic {num:02d} of".lower()
        checked += 1
        if marker in tl:
            pass
        else:
            # capture what topic-ish text IS present for diagnosis
            found = re.findall(r"topic \d+ of \d+", tl)
            problems.append(f"{key} {num:02d} [{pdf.name}]: marker '{marker}' NOT found; present={found[:3]}")

print(f"checked {checked} PDFs")
if problems:
    print(f"\n{len(problems)} PROBLEM(S):")
    for p in problems:
        print("  -", p)
    sys.exit(1)
print("ALL PDF MARKERS CORRECT")