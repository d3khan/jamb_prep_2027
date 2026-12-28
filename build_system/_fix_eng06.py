"""Fix incorrect IPA numeric character references in eng_06 chunk 1.
Correct decimals: ae=230(U+00E6) I-grin... ɪ=618(U+026A)  length=720(U+02D0)
 schwa ə=601(U+0259)  open-o ɔ=596(U+0254)  ʌ=652(U+028C)  ɜ=604(U+025C)
 ʊ=650(U+028A)  ɑ=593  ɒ=594.
"""
import pathlib

p = pathlib.Path("jamb_textbook_bundle/topics/eng_06_oral_vowels_consonants.html")
s = p.read_text(encoding="utf-8")

REPL = [
    # cat: æ = 230 (was wrongly 337)
    ('/&#337;/</span></td><td>cat', '/&#230;/</span></td><td>cat'),
    # cup: ʌ = 652 (was wrongly 660)
    ('/&#660;/</span></td><td>cup', '/&#652;/</span></td><td>cup'),
    # bird monophthong: ɜː = 604 720 (was wrongly 595 720)
    ('/&#595;&#720;/</span></td><td>bird', '/&#604;&#720;/</span></td><td>bird'),
    # about (schwa): ə = 601 (was wrongly 596 = open-o)
    ('/&#596;/</span></td><td>about', '/&#601;/</span></td><td>about'),
    # go: əʊ = 601 650 (was 596 650)
    ('/&#596;&#650;/</span></td><td>go', '/&#601;&#650;/</span></td><td>go'),
    # near: ɪə = 618 601 (was 618 596)
    ('/&#618;&#596;/</span></td><td>near', '/&#618;&#601;/</span></td><td>near'),
    # air: eə = e 601 (was e 596)
    ('/e&#596;/</span></td><td>air', '/e&#601;/</span></td><td>air'),
    # cure: ʊə = 650 601 (was 650 596)
    ('/&#650;&#596;/</span></td><td>cure', '/&#650;&#601;/</span></td><td>cure'),
    # rules box: schwa mentions
    ('SCHWA /&#596;/', 'SCHWA /&#601;/'),
    ('reduce to /&#596;/ when', 'reduce to /&#601;/ when'),
    # rules box: bird vs cup line
    ('/&#596;&#720;/ (bird)', '/&#604;&#720;/ (bird)'),
    ('/&#660;/ (cup-ish)', '/&#652;/ (cup-ish)'),
]

n = 0
for a, b in REPL:
    if a in s:
        s = s.replace(a, b)
        n += 1
    else:
        print("NOT FOUND:", a)
p.write_text(s, encoding="utf-8")
print(f"applied {n}/{len(REPL)} replacements")

# Report any remaining suspicious refs
import re
leftover = sorted(set(re.findall(r"&#(?:337|660|595|596|618|720|601|230|652|604|650|593|594);", s)))
print("refs present after fix:", leftover)