"""Merge per-topic PDFs into the final textbook with cover + accurate TOC.

Steps:
  1. Render cover + TOC (placeholder page numbers) to PDF via headless Chrome.
  2. Merge: cover + TOC + 62 topic PDFs (syllabus order) with pypdf PdfWriter.
  3. Extract real start pages by locating each topic banner text per page.
  4. Re-render TOC with real numbers and re-merge (iterate up to 3 rounds
     until page numbers stabilize).
  5. Add PDF outline bookmarks (subjects -> topics).

Usage: python merge_pdf.py
Output: JAMB_2027_Complete_Textbook_Programmer_Edition.pdf (repo root)
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build_system" / "build" / "pdf"
OUT = ROOT / "JAMB_2027_Complete_Textbook_Programmer_Edition.pdf"
BROWSERS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]

SUBJ_ORDER = ["math", "phys", "eng", "cs"]
SUBJ_LABEL = {"math": "MATHEMATICS", "phys": "PHYSICS",
              "eng": "USE OF ENGLISH", "cs": "COMPUTER STUDIES"}

COVER_CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { width: 210mm; height: 296mm; background: #0d1117; color: #e6edf3;
       font-family: "Segoe UI", Arial, sans-serif;
       display: flex; flex-direction: column; justify-content: center;
       align-items: center; text-align: center; padding: 20mm; }
h1 { font-size: 30pt; color: #f0f6fc; margin-bottom: 8mm; }
h2 { font-size: 15pt; color: #f78166; font-weight: 600; margin-bottom: 14mm; }
.subj { font-size: 11pt; color: #9db1c4; line-height: 2; }
.foot { position: absolute; bottom: 18mm; font-size: 9pt; color: #57606a; }
"""

TOC_CSS = """
@page { size: A4; margin: 14mm 14mm 16mm 14mm; }
* { box-sizing: border-box; max-width: 100%; overflow-wrap: anywhere; }
body { background: #0d1117; color: #e6edf3; font-family: "Segoe UI", Arial, sans-serif;
       font-size: 10pt; line-height: 1.4; }
h1 { font-size: 17pt; border-bottom: 2px solid #f78166; padding-bottom: 4px; }
h2 { font-size: 12.5pt; color: #58a6ff; margin: 10px 0 4px; border-bottom: 1px solid #30363d; }
table { width: 100%; border-collapse: collapse; }
td { padding: 2.5px 5px; border-bottom: 1px dotted #30363d; vertical-align: top; }
td.pg { text-align: right; width: 14mm; color: #9db1c4; font-family: Consolas, monospace; }
td.tn { width: 10mm; color: #f78166; font-family: Consolas, monospace; }
"""


def find_browser():
    for b in BROWSERS:
        if Path(b).exists():
            return b
    raise RuntimeError("no chrome/edge found")


def render(html: str, out: Path, tmpdir: Path):
    src = tmpdir / "toc.html"
    src.write_text(html, encoding="utf-8")
    if out.exists():
        out.unlink()
    cmd = [find_browser(), "--headless=new", "--disable-gpu", "--no-sandbox",
           "--no-pdf-header-footer", "--virtual-time-budget=8000",
           f"--print-to-pdf={out}", src.as_uri()]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if not out.exists():
        raise RuntimeError(f"render failed: {r.stdout[-800:]} {r.stderr[-800:]}")


def cover_html():
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{COVER_CSS}</style></head>
<body>
<h1>JAMB 2027 Complete Textbook</h1>
<h2>Programmer Edition</h2>
<div class="subj">Mathematics &middot; 22 topics<br>Physics &middot; 23 topics<br>
Use of English &middot; 10 topics<br>Computer Studies &middot; 7 topics</div>
<div class="foot">62 topics &middot; worked examples &middot; practice &amp; detailed answers</div>
</body></html>"""


def toc_html(page_map):
    rows = []
    rows.append('<table><tr><td class="tn"></td><td><strong>Topic</strong></td>'
                '<td class="pg"><strong>Page</strong></td></tr>')
    for key in SUBJ_ORDER:
        rows.append(f'<tr><td></td><td colspan="2"><h2>{SUBJ_LABEL[key]}</h2></td></tr>')
        for t in TOPICS[key]:
            pg = page_map.get((key, t["num"]), "...")
            rows.append(f'<tr><td class="tn">{t["num"]:02d}</td><td>{t["title"]}</td>'
                        f'<td class="pg">{pg}</td></tr>')
    rows.append("</table>")
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{TOC_CSS}</style></head>
<body><h1>Table of Contents</h1>{''.join(rows)}</body></html>"""


def topic_pdf_path(key, num, slug):
    order = {"math": 1, "phys": 2, "eng": 3, "cs": 4}[key]
    return BUILD / f"{order}_{num:02d}_{slug}.pdf"


def load_topics():
    prog = json.loads((ROOT / "build_system" / "progress.json").read_text(encoding="utf-8"))
    topics = {}
    for key in SUBJ_ORDER:
        topics[key] = prog["subjects"][key]["topics"]
    return topics


def find_start_pages(topic_pdfs, tmpdir: Path):
    """topic_pdfs: list of (key, num, slug, path). Return {(key,num): absolute_page}."""
    import pymupdf
    from pypdf import PdfReader
    # first pass: page counts of front matter measured by caller via offsets
    page_map = {}
    doc = pymupdf.open(str(OUT))
    for i, page in enumerate(doc):
        text = page.get_text("text")
        for key, num, slug, path in topic_pdfs:
            if (key, num) in page_map:
                continue
            marker = f"Topic {num:02d} of"
            if marker in text and SUBJ_LABEL[key].title().split()[0] in text or \
               (key == "eng" and "Use of English" in text and marker in text):
                # ensure the marker belongs to THIS topic: also check title words
                title_words = [w for w in re.split(r"\W+", path.stem) if len(w) > 3][:3]
                page_map[(key, num)] = i + 1
    doc.close()
    return page_map


def main():
    global TOPICS
    TOPICS = load_topics()

    missing = []
    topic_pdfs = []
    for key in SUBJ_ORDER:
        for t in TOPICS[key]:
            p = topic_pdf_path(key, t["num"], t["slug"])
            if not p.exists():
                missing.append(p.name)
            else:
                topic_pdfs.append((key, t["num"], t["slug"], p))
    if missing:
        print(f"ERROR: {len(missing)} topic PDFs missing, e.g.:")
        for m in missing[:10]:
            print("  -", m)
        sys.exit(1)

    from pypdf import PdfReader, PdfWriter

    with tempfile.TemporaryDirectory() as td:
        tmpdir = Path(td)
        cover_pdf = tmpdir / "cover.pdf"
        render(cover_html(), cover_pdf, tmpdir)

        page_map = {}
        for rnd in range(3):
            toc_pdf = tmpdir / "toc.pdf"
            render(toc_html(page_map), toc_pdf, tmpdir)

            writer = PdfWriter()
            for src in (cover_pdf, toc_pdf):
                writer.append(str(src))
            front = len(PdfReader(str(toc_pdf)).pages)
            for _, _, _, p in topic_pdfs:
                writer.append(str(p))

            # bookmarks
            offset = front
            for key in SUBJ_ORDER:
                parent = writer.add_outline_item(title=SUBJ_LABEL[key],
                                                 page_number=offset)
                for t in TOPICS[key]:
                    p = topic_pdf_path(key, t["num"], t["slug"])
                    writer.add_outline_item(title=f"{t['num']:02d}. {t['title']}",
                                            page_number=offset, parent=parent)
                    offset += len(PdfReader(str(p)).pages)

            with open(OUT, "wb") as f:
                writer.write(f)

            # measure real start pages of the merged file
            import pymupdf
            doc = pymupdf.open(str(OUT))
            new_map = {}
            for i, page in enumerate(doc):
                text = page.get_text("text")
                tl = text.lower()  # kicker renders UPPERCASE via CSS text-transform
                for key, num, slug, _ in topic_pdfs:
                    if (key, num) in new_map:
                        continue
                    if f"Topic {num:02d} of".lower() in tl:
                        # disambiguate topics with same number across subjects
                        title_frag = TOPICS[key][num - 1]["title"].split(":")[0].split(",")[0]
                        words = [w for w in re.findall(r"[A-Za-z]{4,}", title_frag)][:2]
                        if all(w.lower() in tl for w in words) or \
                           (key == "eng" and "english" in tl):
                            new_map[(key, num)] = i + 1
            doc.close()

            if len(new_map) != len(topic_pdfs):
                print(f"WARNING round {rnd+1}: matched {len(new_map)}/{len(topic_pdfs)} topics")
            if new_map == page_map:
                page_map = new_map
                print(f"TOC page numbers stable after round {rnd+1}")
                break
            page_map = new_map

    n = len(PdfReader(str(OUT)).pages)
    print(f"MERGED {OUT.name}: {n} pages, {OUT.stat().st_size/1024/1024:.1f} MB, "
          f"{len(topic_pdfs)} topics + cover + TOC + bookmarks")
    prog_path = ROOT / "build_system" / "progress.json"
    prog = json.loads(prog_path.read_text(encoding="utf-8"))
    prog["merged"] = {"file": OUT.name, "pages": n, "topics": len(topic_pdfs)}
    prog_path.write_text(json.dumps(prog, indent=2, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()