"""Scan every topic HTML for HTML entities INSIDE inline <script> blocks.
Entities there are bugs: widgets/mcq assign via textContent, so '&mdash;' etc.
would show literally. Reports file:line:entity for each occurrence.
"""
import pathlib, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

root = pathlib.Path("jamb_textbook_bundle/topics")
issues = []
for p in sorted(root.glob("*.html")):
    s = p.read_text(encoding="utf-8")
    for m in re.finditer(r"<script>(.*?)</script>", s, re.DOTALL):
        block = m.group(1)
        start_line = s.count("\n", 0, m.start()) + 1
        for em in re.finditer(r"&[a-zA-Z]{2,10};|&#\d+;", block):
            line = start_line + block.count("\n", 0, em.start())
            issues.append(f"{p.name}:{line}: {em.group(0)}")

print(f"{len(issues)} entity-in-script issue(s)")
for i in issues:
    print("  ", i)