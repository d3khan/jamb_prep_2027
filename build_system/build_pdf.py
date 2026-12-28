"""Compile one bundle topic HTML -> PDF with headless Chrome, with the
CONDITIONAL answer-key page break, then run strict text QA.

Two-pass logic (Section 4.3 of plan):
  Pass 1: print with .answer-key-section flowing (page-break-before: auto).
  Locate the "ANSWER KEY" heading in the rendered PDF text. If it lands in
  the TOP half of its page (practice section reached < 50% down the page),
  keep pass 1 (answer key flows, no awkward gap). If it lands at or below
  the 50% line, re-print (pass 2) with page-break-before: always injected
  before .answer-key-section.

Usage:  python build_pdf.py <topics/math_01_...html> [--force-break]
Output: build_system/build/pdf/<order>_<nn>_<slug>.pdf
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUNDLE = ROOT / "jamb_textbook_bundle"
BUILD = ROOT / "build_system" / "build" / "pdf"
QA = ROOT / "build_system" / "qa.py"

BROWSERS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
]
MID_FRAC = 0.5


def find_browser():
    for b in BROWSERS:
        if Path(b).exists():
            return b
    raise RuntimeError("no chrome/edge found")


def print_to_pdf(html_text: str, out: Path, tmpdir: Path):
    src = tmpdir / "print.html"
    src.write_text(html_text, encoding="utf-8")
    if out.exists():
        out.unlink()
    cmd = [find_browser(), "--headless=new", "--disable-gpu", "--no-sandbox",
           "--no-pdf-header-footer", "--virtual-time-budget=10000",
           f"--print-to-pdf={out}", src.as_uri()]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if not out.exists():
        raise RuntimeError(f"pdf not produced: {r.stdout[-1500:]} {r.stderr[-1500:]}")


def inline_css(html_text: str) -> str:
    """Replace the stylesheet link with inline <style> so file:// print never needs fetch."""
    css = (BUNDLE / "styles.css").read_text(encoding="utf-8")
    html_text = re.sub(r'<link rel="stylesheet" href="[^"]*styles\.css">',
                       "<style>\n" + css + "\n</style>", html_text)
    # strip scripts for print (widgets are hidden in print anyway; scripts add nothing)
    html_text = re.sub(r'<script src="[^"]*"></script>', "", html_text)
    return html_text


def stamp_build_time(html_text: str) -> str:
    """Fill the #build-stamp element with the exact build timestamp (screen only;
    .build-stamp is display:none in @media print so PDFs stay clean)."""
    from datetime import datetime, timezone
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    return html_text.replace(
        '<div class="build-stamp" id="build-stamp"></div>',
        f'<div class="build-stamp" id="build-stamp">Built: {ts}</div>')


def force_answer_key_break(html_text: str) -> str:
    return html_text.replace(
        "</head>",
        "<style>.answer-key-section{page-break-before:always!important;}</style></head>")


def answer_key_position(pdf_path: Path):
    """Return (page_index, y_of_heading_top, page_height) for the ANSWER KEY
    heading text, or None if not found."""
    import pymupdf
    doc = pymupdf.open(str(pdf_path))
    result = None
    for i, page in enumerate(doc):
        hits = page.search_for("ANSWER KEY")
        if hits:
            result = (i, hits[0].y0, page.rect.height)
            break
    doc.close()
    return result


def main():
    if len(sys.argv) < 2:
        print("usage: build_pdf.py <topic.html> [--force-break]")
        sys.exit(1)
    src = Path(sys.argv[1]).resolve()
    force_break = "--force-break" in sys.argv

    prog = json.loads((ROOT / "build_system" / "progress.json").read_text(encoding="utf-8"))
    order = num = slug = None
    for subj, data in prog["subjects"].items():
        for t in data["topics"]:
            if src.stem == t["file"][:-5]:
                order, num, slug = data["order"], t["num"], t["slug"]
    if order is None:
        parts = src.stem.split("_", 2)
        order = {"math": 1, "phys": 2, "eng": 3, "cs": 4}.get(parts[0], 0)
        num, slug = int(parts[1]), parts[2]

    BUILD.mkdir(parents=True, exist_ok=True)
    out = BUILD / f"{order}_{num:02d}_{slug}.pdf"

    # stamp the build timestamp into the source page (screen only) and progress log
    from datetime import datetime, timezone
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    src_html = src.read_text(encoding="utf-8")
    src_html = re.sub(r'<div class="build-stamp" id="build-stamp">[^<]*</div>',
                      f'<div class="build-stamp" id="build-stamp">Built: {ts}</div>',
                      src_html)
    if 'id="build-stamp"' not in src_html:
        src_html = src_html.replace(
            "</div><!-- /page -->",
            f'<div class="build-stamp" id="build-stamp">Built: {ts}</div>\n</div><!-- /page -->')
    src.write_text(src_html, encoding="utf-8")

    prog_path = ROOT / "build_system" / "progress.json"
    prog_data = json.loads(prog_path.read_text(encoding="utf-8"))
    for subj, data in prog_data["subjects"].items():
        for t in data["topics"]:
            if src.stem == t["file"][:-5]:
                t["built_at"] = ts
                t["status"] = "pdf_done"
    prog_path.write_text(json.dumps(prog_data, indent=2, ensure_ascii=False), encoding="utf-8")

    html_text = inline_css(src_html)

    with tempfile.TemporaryDirectory() as td:
        tmpdir = Path(td)
        print_to_pdf(html_text, out, tmpdir)

        if not force_break:
            pos = answer_key_position(out)
            if pos is not None:
                pidx, y, h = pos
                if y >= MID_FRAC * h:
                    print(f"pass 1: ANSWER KEY at {y/h:.0%} down page {pidx+1} "
                          f"(practice >= 50%) -> pass 2 with forced break")
                    print_to_pdf(force_answer_key_break(html_text), out, tmpdir)
                else:
                    print(f"pass 1: ANSWER KEY at {y/h:.0%} down page {pidx+1} "
                          f"(practice < 50%) -> keep flowing on same page")
            else:
                print("WARNING: ANSWER KEY text not found in pass 1 output")

    # QA
    html_fails = subprocess.run(
        [sys.executable, str(QA), "html", str(src)], capture_output=True, text=True)
    pdf_fails = subprocess.run(
        [sys.executable, str(QA), "pdf", str(out)], capture_output=True, text=True)
    fails = [l for l in (html_fails.stdout + pdf_fails.stdout).splitlines()
             if l.strip().startswith("-")]
    if html_fails.returncode != 0 or pdf_fails.returncode != 0:
        print("QA FAIL:")
        for f in fails[:60]:
            print(f)
        sys.exit(2)

    from pypdf import PdfReader
    n = len(PdfReader(str(out)).pages)
    size_kb = out.stat().st_size / 1024
    print(f"OK {out.name}: {n} pages, {size_kb:.0f} KB | QA PASS "
          f"(A4, text on every page, margins, ANSWER KEY, conditional break)")


if __name__ == "__main__":
    main()