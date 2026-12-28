"""Apply the 51-day study-plan dates (study_dates.json) across the bundle:
  1. merge study_date/review into existing progress.json topics (statuses preserved)
  2. regenerate index.html with date badges beside each topic link
  3. patch each authored topic page: 'Study Date(s): ...' line in .topic-banner
     (+ review line when present)
  4. regenerate topics.js (nav data now carries study dates)

Usage: python apply_study_dates.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build_system"
BUNDLE = ROOT / "jamb_textbook_bundle"
PROG = BUILD / "progress.json"
DATES = BUILD / "study_dates.json"

SUBJ_ORDER = ["math", "phys", "eng", "cs"]


def badge_text(d):
    if not d:
        return ""
    d = re.sub(r",\s*\d{4}", "", d)
    m = re.match(r"^([A-Za-z]+) (\d+)\s*-\s*(?:([A-Za-z]+) )?(\d+)$", d)
    if m:
        return f"{m.group(1)} {m.group(2)}-{m.group(4)}"
    return d


def main():
    import scaffold
    prog = json.loads(PROG.read_text(encoding="utf-8"))
    dates = json.loads(DATES.read_text(encoding="utf-8"))

    # 1. merge into progress.json (preserve status fields)
    for key in SUBJ_ORDER:
        for t in prog["subjects"][key]["topics"]:
            entry = dates.get(key, {}).get(f"{t['num']:02d}", {})
            t["study_date"] = entry.get("date", "")
            t["review"] = entry.get("review", "")
    PROG.write_text(json.dumps(prog, indent=2, ensure_ascii=False), encoding="utf-8")

    # 2. regenerate index.html with badges
    n = scaffold.write_index(prog, dates)
    print(f"index.html: {n} topic links with date badges")

    # 3. patch topic banners
    patched = skipped = 0
    sub_patch_count = [0]
    for key in SUBJ_ORDER:
        for t in prog["subjects"][key]["topics"]:
            p = BUNDLE / "topics" / t["file"]
            if not p.exists():
                continue
            html = p.read_text(encoding="utf-8")
            if "<!-- stub" in html:
                skipped += 1
                continue
            entry = dates.get(key, {}).get(f"{t['num']:02d}", {})
            date_line = ""
            if entry.get("date"):
                d = entry["date"]
                # multi only for ranges (&, -) or comma-separated day lists like
                # "Jan 5, 6, 9, 10, 2027" — never for a single "Dec 27, 2026" year comma
                multi = ("-" in d or "&" in d or
                         bool(re.search(r"\d,\s*\d{1,2}(?!\d)", d)))
                label = "Study Dates" if multi else "Study Date"
                note = (f' <span class="small">({entry["note"]})</span>'
                        if entry.get("note") else "")
                date_line = (f'  <div class="study-date">{label}: '
                             f'{entry["date"]}{note}</div>\n')
            if entry.get("review"):
                date_line += (f'  <div class="study-date review">Review: '
                              f'{entry["review"]}</div>\n')
            if not date_line:
                skipped += 1
                continue
            # idempotent: remove any previous study-date block, then insert.
            # Use .*? (not [^<]*) so divs containing a nested <span> note are
            # also removed -- otherwise each run stacks another duplicate.
            html = re.sub(r'  <div class="study-date[^"]*">.*?</div>\n', "", html)
            html = re.sub(r'(<div class="topic-banner">)', r"\1\n" + date_line.rstrip("\n"), html, count=1)

            # sub-topic date badges on section headings (multi-day topics)
            for sub_label, sub_date in (entry.get("sub") or {}).items():
                # strip existing badge on this heading first (idempotent)
                pat = re.compile(
                    r"(<h2[^>]*>[^<]*?" + re.escape(sub_label) +
                    r"[^<]*?)(<span class=\"sub-date-badge\">[^<]*</span>)?(</h2>)")
                def repl(m):
                    return (m.group(1) +
                            f'<span class="sub-date-badge" title="Study date: {sub_date}">{sub_date}</span>' +
                            m.group(3))
                html, n_sub = pat.subn(repl, html)
                if n_sub:
                    sub_patch_count[0] += 1

            p.write_text(html, encoding="utf-8")
            patched += 1
    print(f"topic banners patched: {patched} (stubs/unmatched skipped: {skipped}); "
          f"sub-topic badges placed: {sub_patch_count[0]}")

    # 4. regenerate topics.js with dates
    import gen_topics_js
    gen_topics_js.main()


if __name__ == "__main__":
    main()