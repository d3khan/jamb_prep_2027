"""Compile one topic HTML -> PDF with headless Chrome, then run strict QA.

Usage:  python scripts/build_one.py <src_file.html>
Derives build name: <subject_order>_<num>_<slug>.pdf from progress.json.

QA gate (all must pass before the PDF may be marked "done"):
  - PDF exists, non-empty, page count > 2, A4 page size
  - Text extraction non-empty on every page (allowing image-only diagram pages)
  - "ANSWER KEY" present in extracted text
  - .answer-key-section has page-break-before: always in styles.css and is used in HTML
  - No text clipped/overflowing page margins (PyMuPDF span bboxes)
  - HTML source has no side-by-side flex/grid blocks inside .columns,
    no inline white-space:nowrap, and no fixed widths beyond the column
"""
import sys, json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSS = ROOT / "scripts" / "styles.css"

BROWSERS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
]

MARGIN_PT = 14 * 72 / 25.4   # 14mm side margins from @page
TOL_PT = 4.0                 # slack for antialiasing/borders


def find_browser():
    for b in BROWSERS:
        if Path(b).exists():
            return b
    raise RuntimeError("no chrome/edge found")


def qa_pdf(pdf_path):
    """Return list of QA failure strings (empty = pass)."""
    import pymupdf
    fails = []
    doc = pymupdf.open(str(pdf_path))
    if len(doc) <= 2:
        fails.append(f"page_count={len(doc)} <= 2")
        return fails
    all_text = []
    for i, page in enumerate(doc):
        w, h = page.rect.width, page.rect.height
        if not (570 <= w <= 620 and 810 <= h <= 870):
            fails.append(f"page {i+1}: size {w:.0f}x{h:.0f}pt not A4")
        ptext = page.get_text("text")
        if ptext.strip():
            all_text.append(ptext)
        # clipping / overflow: any text span outside the printable area
        for block in page.get_text("dict")["blocks"]:
            if block.get("type") != 0:
                continue
            for line in block["lines"]:
                for span in line["spans"]:
                    x0, y0, x1, y1 = span["bbox"]
                    if x0 < MARGIN_PT - TOL_PT or x1 > w - MARGIN_PT + TOL_PT:
                        fails.append(
                            f"page {i+1}: span outside margins "
                            f"[{x0:.1f},{x1:.1f}] of [{MARGIN_PT:.0f},{w-MARGIN_PT:.0f}]: "
                            f"{span['text'][:40]!r}")
                    if y0 < 2 or y1 > h - 2:
                        fails.append(f"page {i+1}: span touches page edge: {span['text'][:40]!r}")
    text = "\n".join(all_text)
    if len(text.strip()) < 100:
        fails.append(f"extracted text too short ({len(text.strip())} chars)")
    if "ANSWER KEY" not in text.upper():
        fails.append("no ANSWER KEY section in extracted text")
    doc.close()
    return fails


def qa_html(src_path):
    """Static HTML/CSS inspection. Returns list of failure strings."""
    fails = []
    html = src_path.read_text(encoding="utf-8")
    css = CSS.read_text(encoding="utf-8")

    m = re.search(r"\.answer-key-section\s*\{[^}]*\}", css)
    if not m or "page-break-before: always;" not in m.group(0):
        fails.append("styles.css: .answer-key-section missing page-break-before: always;")
    if "answer-key-section" not in html:
        fails.append("HTML: no .answer-key-section element")

    # side-by-side flex/grid inside .columns would clip in narrow columns
    body = html.split('<div class="columns">', 1)[-1]
    if re.search(r"display:\s*(flex|grid)", body, re.I):
        fails.append("HTML: flex/grid block inside .columns (must span or stack)")
    if re.search(r"white-space:\s*nowrap", body, re.I):
        fails.append("HTML: inline white-space:nowrap (clips in columns)")
    for wm in re.finditer(r"(?:min-)?width:\s*(\d{3,})px", body):
        fails.append(f"HTML: fixed width {wm.group(1)}px may overflow column")
    if "../scripts/styles.css" not in html:
        fails.append("HTML: does not link ../scripts/styles.css")
    return fails


def main():
    if len(sys.argv) < 2:
        print("usage: build_one.py <src.html>"); sys.exit(1)
    src = Path(sys.argv[1]).resolve()
    prog = json.loads((ROOT / "progress.json").read_text(encoding="utf-8"))

    order, num, slug = None, None, None
    for subj, data in prog["subjects"].items():
        for t in data["topics"]:
            if src.stem == f"{data['prefix']}_{t['num']:02d}_{t['slug']}":
                order, num, slug = data["order"], t["num"], t["slug"]
    if order is None:
        m = {"math": 1, "phys": 2, "eng": 3, "cs": 4}
        parts = src.stem.split("_", 2)
        order, num, slug = m.get(parts[0], 0), int(parts[1]), parts[2]
    out = ROOT / "build" / f"{order}_{num:02d}_{slug}.pdf"
    out.parent.mkdir(parents=True, exist_ok=True)

    browser = find_browser()
    url = src.as_uri()
    cmd = [browser, "--headless=new", "--disable-gpu", "--no-sandbox",
           "--no-pdf-header-footer", "--virtual-time-budget=10000",
           f"--print-to-pdf={out}", url]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if not out.exists():
        print("ERROR: pdf not produced")
        print(r.stdout[-2000:]); print(r.stderr[-2000:])
        sys.exit(1)

    fails = qa_html(src) + qa_pdf(out)
    if fails:
        print(f"QA FAIL for {out.name}:")
        for f in fails[:40]:
            print("  -", f)
        if len(fails) > 40:
            print(f"  ... and {len(fails)-40} more")
        sys.exit(2)

    from pypdf import PdfReader
    n = len(PdfReader(str(out)).pages)
    size_kb = out.stat().st_size / 1024
    print(f"OK {out.name}: {n} pages, {size_kb:.0f} KB | QA PASS "
          f"(A4, text, ANSWER KEY, page-break, no overflow)")


if __name__ == "__main__":
    main()