"""One-time scaffold: create build_system/ + jamb_textbook_bundle/ structure,
progress.json (from archived topic list), topic stubs, and index.html.

Run once: python build_system/scaffold.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARCHIVE = ROOT / "jamb_textbook_archive"
BUILD = ROOT / "build_system"
BUNDLE = ROOT / "jamb_textbook_bundle"

PROG_SRC = ARCHIVE / "progress.json"

SUBJ_ORDER = ["math", "phys", "eng", "cs"]
SUBJ_LABEL = {
    "math": "Mathematics",
    "phys": "Physics",
    "eng": "Use of English",
    "cs": "Computer Studies",
}


def load_study_dates():
    p = BUILD / "study_dates.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return {}


def badge_text(entry):
    """Compact badge label for the index, e.g. 'Dec 27' or 'Jan 8-9'."""
    if not entry:
        return ""
    d = entry.get("date", "")
    # compact: strip years, collapse 'Jan 8 - Jan 9, 2027' -> 'Jan 8-9'
    import re
    d = re.sub(r",\s*\d{4}", "", d)
    m = re.match(r"^([A-Za-z]+) (\d+)\s*-\s*(?:([A-Za-z]+) )?(\d+)$", d)
    if m:
        return f"{m.group(1)} {m.group(2)}-{m.group(4)}"
    return d


def write_index(prog, dates):
    """(Re)generate index.html with study-date badges. Preserves nothing else."""
    cards = []
    count = 0
    for key in SUBJ_ORDER:
        s = prog["subjects"][key]
        items = []
        for t in s["topics"]:
            count += 1
            entry = dates.get(key, {}).get(f"{t['num']:02d}", {})
            badge = badge_text(entry)
            tip = f'Study date: {entry.get("date", "")}'
            if entry.get("note"):
                tip += f' ({entry["note"]})'
            badge_html = (f'<span class="date-badge" title="{tip}">'
                          f'{badge}</span>') if badge else ""
            review_html = (f'<span class="review-badge" title="Review: {entry.get("review", "")}">'
                           f'rev {badge_text({"date": entry["review"]})}</span>') if entry.get("review") else ""
            items.append(
                f'      <li><a href="./topics/{t["file"]}">'
                f'<span class="tnum">{t["num"]:02d}</span> {t["title"]}{badge_html}{review_html}</a></li>')
        cards.append(
            f'    <section class="subject-card">\n'
            f'      <h2>{s["name"]}</h2>\n'
            f'      <ul class="topic-list">\n' + "\n".join(items) + "\n      </ul>\n"
            f'    </section>')
    index = INDEX_TEMPLATE.replace("{{CARDS}}", "\n".join(cards))
    index = index.replace("{{COUNT}}", str(count))
    (BUNDLE / "index.html").write_text(index, encoding="utf-8")
    return count


def main():
    src = json.loads(PROG_SRC.read_text(encoding="utf-8"))
    dates = load_study_dates()
    prog = {"textbook": src["textbook"], "subjects": {}}
    links = []  # (order, num, prefix, slug, title, subject_label)
    for key in SUBJ_ORDER:
        s = src["subjects"][key]
        topics = []
        for t in s["topics"]:
            fname = f"{s['prefix']}_{t['num']:02d}_{t['slug']}"
            entry = dates.get(key, {}).get(f"{t['num']:02d}", {})
            topics.append({
                "num": t["num"],
                "slug": t["slug"],
                "title": t["title"],
                "file": fname + ".html",
                "status": "pending",
                "study_date": entry.get("date", ""),
                "review": entry.get("review", ""),
            })
            links.append((s["order"], t["num"], fname, t["title"], SUBJ_LABEL[key]))
        prog["subjects"][key] = {
            "order": s["order"],
            "prefix": s["prefix"],
            "name": s["name"],
            "label": SUBJ_LABEL[key],
            "topics": topics,
        }
    (BUILD / "progress.json").write_text(
        json.dumps(prog, indent=2, ensure_ascii=False), encoding="utf-8")

    topics_dir = BUNDLE / "topics"
    topics_dir.mkdir(parents=True, exist_ok=True)
    for order, num, fname, title, label in links:
        p = topics_dir / (fname + ".html")
        if not p.exists():
            p.write_text(
                "<!-- stub: to be authored -->\n", encoding="utf-8")

    n = write_index(prog, dates)
    print(f"scaffold done: {len(links)} topic stubs, progress.json, index.html ({n} links)")


INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>JAMB 2027 Complete Textbook — Programmer Edition</title>
<link rel="stylesheet" href="./styles.css">
</head>
<body class="bundle">
<header class="bundle-header">
  <h1>JAMB 2027 Complete Textbook</h1>
  <p class="subtitle">Programmer Edition &middot; {{COUNT}} topics &middot; Mathematics, Physics, Use of English, Computer Studies</p>
  <button id="theme-toggle" class="theme-toggle" type="button" title="Toggle dark / light theme">Theme: dark</button>
  <p class="theme-note">Static PDF version cannot toggle themes — it is printed in the dark programmer theme by default.</p>
</header>
<main class="bundle-main">
{{CARDS}}
</main>
<footer class="bundle-footer">
  <p>Portable offline bundle &mdash; copy this folder anywhere and open <code>index.html</code>. All links are relative; no network needed.</p>
</footer>
<script src="./app.js"></script>
</body>
</html>
"""

if __name__ == "__main__":
    main()