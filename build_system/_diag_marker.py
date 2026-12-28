"""Diagnose how the kicker extracts from a built PDF."""
import sys, re
import pymupdf
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

pdf = Path("build_system/build/pdf/2_14_wave_motion_sound_resonance.pdf")
doc = pymupdf.open(str(pdf))
txt = doc[0].get_text("text")
doc.close()

print("=== every 'Topic' occurrence with 24 chars after (repr) ===")
for m in re.finditer(r"Topic", txt):
    print(repr(txt[m.start():m.start()+24]))

print()
print("merge-substring tests:")
print("  'Topic 14 of' in text:", "Topic 14 of" in txt)
print("  'Topic 13 of' in text:", "Topic 13 of" in txt)
print("  'Topic 14 of 23' in text:", "Topic 14 of 23" in txt)
print()
print("=== first 220 chars raw ===")
print(repr(txt[:220]))