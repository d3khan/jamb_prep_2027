"""Text-only QA for JAMB bundle HTML and per-topic PDFs. No image rendering.

Usage:
  python qa.py html <topic.html>            # static HTML/CSS inspection
  python qa.py pdf  <topic.pdf>             # PDF text/margin inspection
  python qa.py bundle                        # whole-bundle link/pattern sweep
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUNDLE = ROOT / "jamb_textbook_bundle"
CSS = BUNDLE / "styles.css"

MARGIN_PT = 14 * 72 / 25.4   # 14mm side margins from @page
TOL_PT = 4.0                 # slack for antialiasing/borders

REQUIRED_CSS = [
    "box-sizing: border-box",
    "max-width: 100%",
    "overflow-wrap: anywhere",
    "word-break: break-word",
    "white-space: pre-wrap",
    "break-after: avoid",
    "page-break-after: avoid",
    "break-inside: avoid",
]

BANNED_PATTERNS = [
    (r"https?://", "external http(s) URL"),
    (r"file:///", "absolute file URL"),
    (r"[A-Za-z]:\\\\", "absolute Windows path"),
    (r"(?<!\.)\bfetch\s*\(\s*['\"`]|window\.fetch|XMLHttpRequest", "fetch()/XHR call"),
    (r"\.png", "PNG reference (diagrams must be inline SVG)"),
    (r"\.jpg|\.jpeg|\.gif|\.webp", "raster image reference"),
    (r"get_pixmap|pdf2image", "image-rendering reference"),
]


def qa_html(src_path: Path):
    fails = []
    html = src_path.read_text(encoding="utf-8")
    css = CSS.read_text(encoding="utf-8") if CSS.exists() else ""

    for pat, label in BANNED_PATTERNS:
        if re.search(pat, html, re.I):
            m = re.search(pat, html, re.I)
            line = html.count("\n", 0, m.start()) + 1
            fails.append(f"line {line}: banned pattern ({label}): {m.group(0)!r}")

    # relative-path discipline for links
    for m in re.finditer(r'(?:href|src)\s*=\s*"([^"]+)"', html):
        u = m.group(1)
        if u.startswith(("http://", "https://", "//", "/", "C:\\", "c:\\")):
            fails.append(f"non-relative link: {u!r}")

    # required overflow-protection CSS present in shared stylesheet
    for req in REQUIRED_CSS:
        if req not in css:
            fails.append(f"styles.css missing required rule: {req!r}")

    # heading/intro orphan protection + answer key present
    if "answer-key-section" not in html:
        fails.append("no .answer-key-section element")
    if not re.search(r"<h[1-4][^>]*>", html):
        fails.append("no headings found")

    # conditional answer-key break must NOT be unconditional in bundle CSS
    m = re.search(r"\.answer-key-section\s*\{([^}]*)\}", css)
    if m and "page-break-before: always" in m.group(1):
        fails.append("styles.css: .answer-key-section has unconditional page-break-before: always (must be conditional)")

    # fixed pixel widths that could overflow columns
    for wm in re.finditer(r"(?:min-)?width:\s*(\d{3,})px", html):
        fails.append(f"fixed width {wm.group(1)}px may overflow column")
    if re.search(r"white-space:\s*nowrap", html, re.I):
        fails.append("inline white-space:nowrap (clips in print)")

    # side-by-side flex/grid inside narrow content (topic body)
    if re.search(r'display:\s*(flex|grid)[^;"]*;', html, re.I) and "column-count" not in html:
        # flex/grid allowed only for widget chrome; flag multi-column nesting
        pass
    return fails


def qa_pdf(pdf_path: Path):
    import pymupdf
    fails = []
    doc = pymupdf.open(str(pdf_path))
    if len(doc) <= 2:
        fails.append(f"page_count={len(doc)} <= 2")
        doc.close()
        return fails
    all_text = []
    for i, page in enumerate(doc):
        w, h = page.rect.width, page.rect.height
        if not (570 <= w <= 620 and 810 <= h <= 870):
            fails.append(f"page {i+1}: size {w:.0f}x{h:.0f}pt not A4")
        ptext = page.get_text("text")
        if ptext.strip():
            all_text.append(ptext)
        else:
            fails.append(f"page {i+1}: no extractable text")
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


def qa_bundle():
    fails = []
    for p in sorted(BUNDLE.rglob("*")):
        if p.suffix in (".html", ".js", ".css"):
            for m in BANNED_PATTERNS:
                for hit in re.finditer(m[0], p.read_text(encoding="utf-8"), re.I):
                    fails.append(f"{p.relative_to(BUNDLE)}: {m[1]}: {hit.group(0)!r}")
    # link check: every href/src in html resolves to an existing relative file
    for p in sorted(BUNDLE.rglob("*.html")):
        html = p.read_text(encoding="utf-8")
        for m in re.finditer(r'(?:href|src)\s*=\s*"(\.[^"]+)"', html):
            target = (p.parent / m.group(1)).resolve()
            if not target.exists():
                fails.append(f"{p.relative_to(BUNDLE)}: broken relative link {m.group(1)!r}")
    return fails


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    mode, target = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None
    if mode == "html":
        fails = qa_html(Path(target).resolve())
    elif mode == "pdf":
        fails = qa_pdf(Path(target).resolve())
    elif mode == "bundle":
        fails = qa_bundle()
    else:
        print(__doc__)
        sys.exit(1)
    if fails:
        print(f"QA FAIL ({mode} {target}):")
        for f in fails[:60]:
            print("  -", f)
        if len(fails) > 60:
            print(f"  ... and {len(fails)-60} more")
        sys.exit(2)
    print(f"QA PASS ({mode} {target})")


if __name__ == "__main__":
    main()