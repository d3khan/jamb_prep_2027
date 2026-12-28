import re, pathlib, sys
target = sys.argv[1] if len(sys.argv) > 1 else "jamb_textbook_bundle/topics/eng_06_oral_vowels_consonants.html"
p = pathlib.Path(target)
s = p.read_text(encoding="utf-8")
refs = sorted(set(int(m.group(1)) for m in re.finditer(r"&#(\d+);", s)))
print("FILE:", target)
print("Found refs:", refs)
valid = {230:"ae",240:"dh",331:"eng",593:"script a",594:"script o",596:"open o",601:"schwa",604:"open e",618:"small cap I",643:"esh",650:"small u",652:"turned v",658:"ezh",712:"primary stress",716:"secondary stress",720:"length",952:"theta"}
bad = [r for r in refs if r not in valid]
print("UNEXPECTED/invalid refs:", bad, {r: hex(r) for r in bad})
