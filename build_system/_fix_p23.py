"""One-shot fix of garbled subscript entities in physics 23 chunk 1."""
import pathlib

p = pathlib.Path("jamb_textbook_bundle/topics/phys_23_electronics_logic_gates.html")
s = p.read_text(encoding="utf-8")

# Order matters: replace the longest garbled run first.
before = s
s = s.replace("V&#8342;&#8337;&#8320;&#8342;", "V<sub>d</sub>")   # diode drop
s = s.replace("V&#8342;", "V<sub>s</sub>")                          # supply voltage
s = s.replace("B&#8202;", "B&prime;")                               # De Morgan B-prime

p.write_text(s, encoding="utf-8")
print("changed:", before != s)
print("remaining bad entities:",
      sum(s.count(x) for x in ["&#8342;", "&#8337;", "&#8320;", "&#8202;"]))