"""One-shot repair: restore T2 answer + T3/T4/T5 questions in physics 16."""
import pathlib

p = pathlib.Path("jamb_textbook_bundle/topics/phys_16_electrostatics_capacitors.html")
lines = p.read_text(encoding="utf-8").splitlines()

start = end = None
for i, ln in enumerate(lines):
    if 'qtag">T2.</span> Find the electric field 0.2 m' in ln:
        start = i
    if 'qtag">T6.</span> Find the energy stored' in ln:
        end = i
        break
if start is None or end is None:
    raise SystemExit("anchors not found")

new_block = [
    lines[start],  # keep the T2 question line as-is
    '<div class="theory-final">[Final Answer: 1.125&times;10<sup>&minus;6</sup> N/C]</div></div>',
    '',
    '<div class="question"><span class="qtag">T3.</span> A capacitor holds 1&times;10<sup>&minus;5</sup> C at 50 V. Find its capacitance.',
    '<div class="theory-final">[Final Answer: 2&times;10<sup>&minus;7</sup> F = 0.2 &micro;F]</div></div>',
    '',
    '<div class="question"><span class="qtag">T4.</span> Find the combined capacitance of 4&micro;F and 6&micro;F in SERIES. <em>(Multi-concept: reciprocal sum.)</em>',
    '<div class="theory-final">[Final Answer: 2.4 &micro;F]</div></div>',
    '',
    '<div class="question"><span class="qtag">T5.</span> Find the combined capacitance of 4&micro;F and 6&micro;F in PARALLEL.',
    '<div class="theory-final">[Final Answer: 10 &micro;F]</div></div>',
    '',
]
lines[start:end] = new_block
p.write_text("\n".join(lines), encoding="utf-8")
print("repaired: T2 answer fixed; T3/T4/T5 restored")