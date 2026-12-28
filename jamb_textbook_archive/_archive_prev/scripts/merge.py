"""Final merge: cover page + master TOC + all topic PDFs -> one master PDF.

Usage: python scripts/merge.py
Requires every topic marked done in progress.json and its PDF in build/.
"""
import json, sys
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from weasyprint import HTML

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
SRC = ROOT / "src"
CSS = ROOT / "scripts" / "styles.css"
OUT = ROOT / "JAMB_2027_Complete_Textbook_Programmer_Edition.pdf"

COVER_HTML = """<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="{css}"></head><body>
<div class="cover">
  <div class="tag">// JAMB 2027 // UTME COMPLETE STUDY GUIDE //</div>
  <h1>JAMB 2027<br>Complete Textbook</h1>
  <h2>Programmer Edition</h2>
  <div class="tag" style="margin-top:14mm">
    MATHEMATICS &nbsp;&bull;&nbsp; PHYSICS &nbsp;&bull;&nbsp; USE OF ENGLISH<br><br>
    COMPUTER STUDIES
  </div>
  <div class="tag" style="margin-top:20mm">
    62 TOPICS &bull; WORKED EXAMPLES &bull; PRACTICE MCQs<br>
    PAGE-FLIPPED ANSWER KEYS &bull; FULLY OFFLINE
  </div>
  <div class="tag" style="margin-top:24mm">Compiled {date}</div>
</div>
</body></html>"""

def toc_html(entries, css_path, start_offset):
    rows = []
    pg = start_offset
    for e in entries:
        if e["kind"] == "subject":
            rows.append(f'<tr class="subject-head"><td colspan="2">{e["title"]}</td></tr>')
            pg = e["start"]
        else:
            rows.append(f'<tr><td>{e["num"]:02d}. &nbsp;{e["title"]}</td>'
                        f'<td class="pg">{e["start"]}</td></tr>')
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="{css_path}"></head><body>
<div class="banner"><div class="subj">Master Reference</div>
<h1>Table of Contents</h1></div>
<div class="columns">
<table class="toc">
<tr><th>Topic</th><th style="text-align:right">Page</th></tr>
{''.join(rows)}
</table>
</div>
</body></html>"""

def render(html_text, out_path):
    HTML(string=html_text, base_url=str(SRC)).write_pdf(str(out_path))
    return len(PdfReader(str(out_path)).pages)

def main():
    import datetime
    prog = json.loads((ROOT / "progress.json").read_text(encoding="utf-8"))
    entries = []   # list of dicts for TOC
    pdfs = []      # (path, pages)
    for sname, data in prog["subjects"].items():
        subject_entries = []
        for t in data["topics"]:
            if t["status"] != "done":
                print(f"ERROR: {sname} {t['num']:02d} not done"); sys.exit(1)
            name = f"{data['order']}_{t['num']:02d}_{t['slug']}.pdf"
            p = BUILD / name
            if not p.exists():
                print(f"ERROR: missing {p}"); sys.exit(1)
            pages = len(PdfReader(str(p)).pages)
            subject_entries.append({"kind": "topic", "num": t["num"],
                                    "title": t["title"], "path": p, "pages": pages})
            pdfs.append(p)
        entries.append({"kind": "subject", "title": sname.replace("_", " ").upper(),
                        "start": None, "children": subject_entries})

    # two-pass TOC pagination: cover=1 page, TOC = T pages
    toc_pages = 1
    for _ in range(4):
        base = 1 + toc_pages  # first topic page in merged doc
        # build TOC entries with computed starts
        toc_entries = []
        for e in entries:
            pg = base
            for c in e["children"]:
                toc_entries.append({"kind": "topic", "num": c["num"],
                                    "title": c["title"], "start": pg})
                pg += c["pages"]
            e["start"] = pg  # first topic page of subject
            # subject head row inserted before its topics: adjust display order
        # reorder: subject head before its topics
        ordered = []
        for e in entries:
            ordered.append({"kind": "subject", "title": e["title"], "start": e["start"]})
            ordered.extend([te for te in toc_entries
                            if te["title"] in [c["title"] for c in e["children"]]])
        html_text = toc_html(ordered, str(CSS), base)
        (SRC / "_toc.html").write_text(html_text, encoding="utf-8")
        new_toc_pages = render(html_text, BUILD / "00_toc.pdf")
        if new_toc_pages == toc_pages:
            break
        toc_pages = new_toc_pages

    # cover
    (SRC / "_cover.html").write_text(
        COVER_HTML.format(css=str(CSS), date=datetime.date.today().isoformat()),
        encoding="utf-8")
    render((SRC / "_cover.html").read_text(encoding="utf-8"), BUILD / "00_cover.pdf")

    writer = PdfWriter()
    for p in [BUILD / "00_cover.pdf", BUILD / "00_toc.pdf"] + pdfs:
        reader = PdfReader(str(p))
        for page in reader.pages:
            writer.add_page(page)
    with open(OUT, "wb") as f:
        writer.write(f)

    total = len(PdfReader(str(OUT)).pages)
    print(f"MERGED: {OUT}")
    print(f"pages: {total}, size: {OUT.stat().st_size/1024/1024:.1f} MB")

if __name__ == "__main__":
    main()