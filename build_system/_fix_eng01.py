"""Fix the HONYMS typo and replace IPA characters in eng_01 with plain ASCII
descriptions (IPA glyphs risk missing-font boxes in the monospace print font)."""
import pathlib, re

p = pathlib.Path("jamb_textbook_bundle/topics/eng_01_lexis_synonyms_antonyms_context.html")
s = p.read_text(encoding="utf-8")
b = s

# 1. HONYMS -> HOMONYMS (normalise the trailing spaces for <pre> alignment)
s = re.sub(r"HONYMS:\s+same sound", "HOMONYMS:    same sound", s)

# 2. Replace the IPA homograph example line with a clean ASCII version.
s = re.sub(
    r"(?m)^[ ]*lead /.*$",
    "             lead (to guide) vs lead (the metal);  bow (to bend) vs bow (a ship&rsquo;s front).",
    s,
)

p.write_text(s, encoding="utf-8")
print("changed:", b != s)

# Report any remaining non-ASCII beyond common punctuation entities (should be none literal)
allowed = set("\u2212\u2192\u00b0\u2014\u00b7\u00d7\u2074\u2248\u21d2\u00b3\u00b2\u2081\u2082\u2713\u03bc\u2080\u221e")
bad = sorted({c for c in s if ord(c) > 127 and c not in allowed})
print("remaining literal non-ascii:", ["U+%04X" % ord(c) for c in bad] if bad else "none")