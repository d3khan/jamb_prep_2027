"""Verify every calculation for Math 17 — Circle Geometry Theorems.
Run: python verify_math_17.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: angle at centre = 2 x angle at circumference: 80 -> 40
ck("WE1", 80 / 2, 40.0, 1e-9)
# WE2: angle in semicircle = 90
ck("WE2", 90, 90)
# WE3: cyclic quadrilateral: 180 - 70 = 110
ck("WE3", 180 - 70, 110)
# WE4: tangent perpendicular: 90 - 35 = 55
ck("WE4", 90 - 35, 55)
# WE5: isosceles radius triangle: apex 40 -> base angles (180-40)/2 = 70
ck("WE5", (180 - 40) / 2, 70.0, 1e-9)
# WE6: same segment: equal to 65
ck("WE6", 65, 65)
# WE7: chord distance: r=10, chord=16 -> half=8, d = sqrt(100-64) = 6
ck("WE7", math.sqrt(10**2 - 8**2), 6.0, 1e-9)
# WE8: two tangents: angle between tangents = 180 - central: 180 - 110 = 70
ck("WE8", 180 - 110, 70)

# ---------- objective questions ----------
# Q1 angle at centre 100 -> circumference angle = 50 (A 50 B 100 C 200 D 25) -> A
ck("Q1", 100 / 2, 50.0, 1e-9)
# Q2 angle in semicircle = 90 (A 45 B 90 C 180 D 60) -> B
ck("Q2", 90, 90)
# Q3 cyclic quad angle 80 -> opposite = 100 (A 80 B 100 C 90 D 260) -> B
ck("Q3", 180 - 80, 100)
# Q4 tangent-radius angle = 90 (A 45 B 60 C 90 D 180) -> C
ck("Q4", 90, 90)
# Q5 same segment angle equal to 55 = 55 (A 55 B 125 C 35 D 90) -> A
ck("Q5", 55, 55)
# Q6 isosceles: central 70 -> base angle = 55 (A 55 B 70 C 35 D 110) -> A
ck("Q6", (180 - 70) / 2, 55.0, 1e-9)
# Q7 cyclic quad angles 3x and x: 4x = 180 -> x=45, 3x=135 (A 45,135 B 60,120 C 90,90 D 30,150) -> A
ck("Q7a", 180 / 4, 45.0, 1e-9)
ck("Q7b", 3 * 45, 135.0, 1e-9)
# Q8 angle between tangents when central (at centre, opposite arc) ... standard: angle between two tangents + angle at centre (minor) = 180. central 120 -> tangents 60 (A 60 B 120 C 30 D 90) -> A
ck("Q8", 180 - 120, 60)
# Q9 chord 12, r 10 -> distance = sqrt(100-36) = 8 (A 8 B 6 C 5 D 4) -> A
ck("Q9", math.sqrt(100 - 36), 8.0, 1e-9)
# Q10 angle at circumference for arc subtending 140 at centre = 70 (A 70 B 140 C 35 D 280) -> A
ck("Q10", 140 / 2, 70.0, 1e-9)
# Q11 cyclic quad: angle 105 -> opposite 75 (A 75 B 105 C 15 D 255) -> A
ck("Q11", 180 - 105, 75)
# Q12 tangent from external point, radius 5, distance from centre 13 -> tangent length = 12 (A 12 B 8 C 18 D 144) -> A
ck("Q12", math.sqrt(13**2 - 5**2), 12.0, 1e-9)
# Q13 angle in major segment if minor-segment angle... same segment: angle subtended by same arc in same segment equal. minor arc angle 40 in segment -> same = 40 (A 40 B 140 C 50 D 90) -> A
ck("Q13", 40, 40)
# Q14 perpendicular from centre to chord bisects it: chord 14 -> half = 7 (A 7 B 14 C 3.5 D 28) -> A
ck("Q14", 14 / 2, 7.0, 1e-9)
# Q15 angle between tangent and chord (alternate segment) equals angle in alternate segment: 65 (A 65 B 25 C 115 D 130) -> A
ck("Q15", 65, 65)

# ---------- theory questions ----------
# T1 central 130 -> circumference 65
ck("T1", 130 / 2, 65.0, 1e-9)
# T2 cyclic quad 2x and 3x: 5x=180 -> x=36; angles 72, 108
ck("T2a", 180 / 5, 36.0, 1e-9)
ck("T2b", 2 * 36, 72.0, 1e-9)
ck("T2c", 3 * 36, 108.0, 1e-9)
# T3 tangent radius 6, external distance 10 -> tangent = 8
ck("T3", math.sqrt(100 - 36), 8.0, 1e-9)
# T4 chord 24, r 13 -> distance = sqrt(169-144) = 5
ck("T4", math.sqrt(169 - 144), 5.0, 1e-9)
# T5 semicircle triangle: angle 90, one angle 35 -> other 55
ck("T5", 90 - 35, 55)
# T6 isosceles radius triangle: base angle 65 -> apex (central) = 50
ck("T6", 180 - 130, 50)
# T7 angle between tangents 40 -> reflex/central: minor central = 140
ck("T7", 180 - 40, 140)
# T8 cyclic quad opposite ratio 2:7: 9 parts = 180 -> 20; angles 40, 140
ck("T8a", 180 / 9, 20.0, 1e-9)
ck("T8b", 2 * 20, 40.0, 1e-9)
ck("T8c", 7 * 20, 140.0, 1e-9)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")