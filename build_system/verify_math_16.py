"""Verify every calculation for Math 16 — Euclidean Geometry (Angles, Triangles & Polygons).
Run: python verify_math_16.py   (must print ALL PASS)
"""
import sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: angles on a straight line: 180 - 65 = 115
ck("WE1", 180 - 65, 115)
# WE2: angles at a point: 360 - (100+80+90) = 90
ck("WE2", 360 - (100 + 80 + 90), 90)
# WE3: vertically opposite: 47
ck("WE3", 47, 47)
# WE4: co-interior (allied): 180 - 110 = 70
ck("WE4", 180 - 110, 70)
# WE5: triangle angles: 180 - (65 + 45) = 70
ck("WE5", 180 - (65 + 45), 70)
# WE6: isosceles apex 40: base = (180-40)/2 = 70
ck("WE6", (180 - 40) / 2, 70.0, 1e-9)
# WE7: exterior angle = sum of two opposite interiors: 50 + 70 = 120; check 180-60=120 ✓
ck("WE7", 50 + 70, 120)
ck("WE7b", 180 - 60, 120)
# WE8: polygon sum (n-2)*180: pentagon n=5 -> 540; hexagon -> 720
ck("WE8 penta", (5 - 2) * 180, 540)
ck("WE8 hexa", (6 - 2) * 180, 720)
# WE9: regular polygon interior angle: hexagon 720/6 = 120; decagon 1440/10 = 144
ck("WE9 hexa", (6 - 2) * 180 / 6, 120.0, 1e-9)
ck("WE9 decagon", (10 - 2) * 180 / 10, 144.0, 1e-9)

# ---------- objective questions ----------
# Q1 angle on straight line with 118: 62 (A 62 B 72 C 52 D 242) -> A
ck("Q1", 180 - 118, 62)
# Q2 angles at a point 3 known 90,100,70: fourth = 100 (A 100 B 90 C 80 D 110) -> A
ck("Q2", 360 - (90 + 100 + 70), 100)
# Q3 vertically opposite of 125 = 125 (A 55 B 125 C 235 D 65) -> B
ck("Q3", 125, 125)
# Q4 co-interior with 75: 105 (A 75 B 105 C 15 D 285) -> B
ck("Q4", 180 - 75, 105)
# Q5 triangle angles 90, 35: third = 55 (A 55 B 65 C 45 D 125) -> A
ck("Q5", 180 - 125, 55)
# Q6 isosceles base angles 70 each: apex = 40 (A 40 B 70 C 110 D 35) -> A
ck("Q6", 180 - 140, 40)
# Q7 exterior angle 110, one opposite interior 60: other = 50 (A 50 B 60 C 70 D 170) -> A
ck("Q7", 110 - 60, 50)
# Q8 sum of interior angles of an octagon: 1080 (A 720 B 900 C 1080 D 1440) -> C
ck("Q8", (8 - 2) * 180, 1080)
# Q9 interior angle of regular pentagon: 108 (A 72 B 90 C 108 D 120) -> C
ck("Q9", (5 - 2) * 180 / 5, 108.0, 1e-9)
# Q10 corresponding angle to 55 (parallel lines) = 55 (A 55 B 125 C 35 D 90) -> A
ck("Q10", 55, 55)
# Q11 alternate angle to 80 = 80 (A 80 B 100 C 10 D 170) -> A
ck("Q11", 80, 80)
# Q12 each interior angle of regular decagon = 144 (A 120 B 135 C 144 D 150) -> C
ck("Q12", (10 - 2) * 180 / 10, 144.0, 1e-9)
# Q13 exterior angle of regular hexagon = 60 (A 60 B 120 C 30 D 90) -> A
ck("Q13", 360 / 6, 60.0, 1e-9)
# Q14 triangle with angles in ratio 1:2:3 -> largest = 90 (A 90 B 60 C 30 D 45) -> A
#   parts: 180/6 = 30; angles 30, 60, 90
ck("Q14", 180 * 3 / 6, 90.0, 1e-9)
# Q15 how many sides if interior sum = 1260? (n-2)*180=1260 -> n-2=7 -> n=9 (A 9 B 8 C 7 D 10) -> A
ck("Q15", 1260 // 180 + 2, 9)

# ---------- theory questions ----------
# T1 parallel lines, one angle 115: corresponding = 115, alternate = 115, co-interior = 65
ck("T1 corr", 115, 115)
ck("T1 co-int", 180 - 115, 65)
# T2 isosceles apex 36: base angles = 72 each
ck("T2", (180 - 36) / 2, 72.0, 1e-9)
# T3 regular polygon interior 144: exterior = 36; n = 360/36 = 10
ck("T3 ext", 180 - 144, 36)
ck("T3 n", 360 / 36, 10.0, 1e-9)
# T4 sum of interior angles of 12-gon: 1800
ck("T4", (12 - 2) * 180, 1800)
# T5 triangle with angles x, x, 40: x = 70
ck("T5", (180 - 40) / 2, 70.0, 1e-9)
# T6 exterior angle of regular pentagon = 72; interior = 108
ck("T6 ext", 360 / 5, 72.0, 1e-9)
ck("T6 int", 180 - 72, 108.0, 1e-9)
# T7 interior angle of regular octagon = 135
ck("T7", (8 - 2) * 180 / 8, 135.0, 1e-9)
# T8 co-interior angles: one is 3x the other: 4x = 180 -> 45 and 135
ck("T8a", 180 / 4, 45.0, 1e-9)
ck("T8b", 3 * 45, 135.0, 1e-9)
ck("T8 sum", 45 + 135, 180.0, 1e-9)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")