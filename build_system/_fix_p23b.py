"""One-shot fix of garbled entities re-introduced by physics 23 chunks 2-3."""
import pathlib

p = pathlib.Path("jamb_textbook_bundle/topics/phys_23_electronics_logic_gates.html")
s = p.read_text(encoding="utf-8")
before = s

# 1. De Morgan hair-space -> prime (Section 4 rule box)
s = s.replace("B&#8202;", "B&prime;")
# 2. V_k garbled -> V_s (supply voltage) in answer key
s = s.replace("V&#8342;", "V<sub>s</sub>")
# 3. T7 broken exponent run
s = s.replace(
    "Functions = 2^(2&#8319;) = 2^(2&sup3;) = 2&#8310;... = 2&#8312; = 256. "
    "(3 inputs &rarr; 8 rows &rarr; 2&#8310;... each row 0/1 &rarr; 2&#8312; = 256.)",
    "Functions = 2^(2&#8319;) = 2^(2&sup3;) = 2&#8312; = 256. "
    "(3 inputs &rarr; 8 rows; each row 0/1 &rarr; 2&#8312; = 256.)",
)

p.write_text(s, encoding="utf-8")
bad = sum(s.count(x) for x in ["&#8342;", "&#8337;", "&#8320;", "&#8202;", "&#8310;", "&#8313;", "&#8311;", "&#8315;"])
print("changed:", before != s, "| remaining bad entities:", bad)