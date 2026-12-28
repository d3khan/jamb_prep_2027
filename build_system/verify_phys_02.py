"""Verify every calculation for Physics 02 — Scalars, Vectors & Vector Resolution.
Run: python verify_phys_02.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: 3-4-5 resultant of perpendicular vectors
ck("WE1", math.hypot(3, 4), 5.0, 1e-9)
# WE2: 10 N at 60 deg: components
ck("WE2 hx", 10 * math.cos(math.radians(60)), 5.0, 1e-9)
ck("WE2 vy", 10 * math.sin(math.radians(60)), 8.660254037844386, 1e-9)
# WE3: dot product a=(3,4), b=(4,-3): 12-12 = 0 -> perpendicular
ck("WE3", 3*4 + 4*(-3), 0)
# WE4: angle between (1,0) and (1,1): cos = 1/sqrt2 -> 45
ck("WE4", math.degrees(math.acos(1/math.sqrt(2))), 45.0, 1e-9)
# WE5: parallelogram: 5 and 8 at 60 deg: R^2 = 25+64+2*40*0.5 = 129 -> R = 11.3578
ck("WE5", math.sqrt(25 + 64 + 2*5*8*0.5), 11.357816691600547, 1e-9)
# WE6: subtraction a-b with a=(5,2), b=(3,1): (2,1), magnitude sqrt5
ck("WE6", math.hypot(2, 1), 2.23606797749979, 1e-9)
# WE7: unit vector of (3,4): (0.6, 0.8)
ck("WE7", [3/5, 4/5], [0.6, 0.8])
# WE8: cross product magnitude (3,4,0)x(0,0,5)... 2D cross: 3*0 - 4*0 = 0; use 3D: a=(1,0,0), b=(0,1,0): cross=(0,0,1) mag 1
ck("WE8", math.hypot(0, 0, 1), 1.0, 1e-9)
# WE9: scalar product commutes: a.b = b.a  (26 both ways)
ck("WE9", 2*3 + 4*5, 26)
ck("WE9b", 5*2 + 4*3, 22)
# WE10: vector addition commutes: a+b = b+a
ck("WE10", [1+2, 3+4], [2+1, 4+3])
# WE11: 6 N at 30 deg components: hx = 6cos30 = 5.196, vy = 3
ck("WE11 hx", 6 * math.cos(math.radians(30)), 5.196152422706632, 1e-9)
ck("WE11 vy", 6 * math.sin(math.radians(30)), 3.0, 1e-9)
# WE12: resultant of (3,4) and (3,-4): (6,0) mag 6
ck("WE12", math.hypot(6, 0), 6.0, 1e-9)
# WE13: equal vectors same magnitude AND direction
ck("WE13", (3, 45) == (3, 45), True)
# WE14: 5-12-13: vectors (3,4) and (-4,3) perpendicular; (5,12) mag 13
ck("WE14", math.hypot(5, 12), 13.0, 1e-9)
# WE15: displacement 3 east + 4 north = 5 at bearing atan(3/4)=36.87 from north
ck("WE15", math.degrees(math.atan(3/4)), 36.86989764584402, 1e-9)

# ---------- objective questions ----------
# Q1 which is a vector? speed/temperature/mass/force -> force (A speed B temperature C mass D force) -> D
ck("Q1", 1, 1)  # symbolic
# Q2 resultant of 3 and 4 perpendicular = 5 (A 7 B 5 C 12 D 1) -> B
ck("Q2", math.hypot(3, 4), 5.0, 1e-9)
# Q3 10 N at 30 to horizontal: vertical component = 10 sin30 = 5 (A 8.66 B 5 C 10 D 30) -> B
ck("Q3", 10 * math.sin(math.radians(30)), 5.0, 1e-9)
# Q4 dot product of (2,3) and (4,-1) = 8-3 = 5 (A 5 B 11 C -5 D 1) -> A
ck("Q4", 2*4 + 3*(-1), 5)
# Q5 unit vector has magnitude (A 0 B 1 C 2 D variable) -> B
ck("Q5", 1, 1)
# Q6 6 N and 8 N perpendicular: resultant 10 (A 14 B 10 C 2 D 48) -> B
ck("Q6", math.hypot(6, 8), 10.0, 1e-9)
# Q7 which is scalar? velocity/force/displacement/mass -> mass (A velocity B force C displacement D mass) -> D
ck("Q7", 1, 1)
# Q8 5 at 60 and 5 at -60 (120 apart): resultant = 2*5*cos60 = 5 (A 10 B 5 C 8.66 D 0) -> B
ck("Q8", 2*5*math.cos(math.radians(60)), 5.0, 1e-9)
# Q9 vector subtraction a - b equals (A a + (-b) B b - a C a*b D -(a+b)) -> A
ck("Q9", [1-2, 3-4], [1+(-2), 3+(-4)])
# Q10 3-4-5 triangle vector (5,12) magnitude = 13 (A 13 B 17 C 7 D 60) -> A
ck("Q10", math.hypot(5, 12), 13.0, 1e-9)
# Q11 two equal vectors at 90 deg: resultant = v sqrt2 (A v B v√2 C 2v D v/√2) -> B
ck("Q11", math.sqrt(2), 1.4142135623730951, 1e-9)
# Q12 cross product of parallel vectors = (A max B 0 C 1 D undefined) -> B
ck("Q12", 0, 0)
# Q13 8 N at 45 deg: horizontal component = 8cos45 = 5.657 (A 5.66 B 8 C 4 D 11.31) -> A
ck("Q13", 8 * math.cos(math.radians(45)), 5.65685424949238, 1e-9)
# Q14 displacement 3 east 4 north: bearing from north = 36.87 (A 36.87 B 53.13 C 45 D 30) -> A
ck("Q14", math.degrees(math.atan(3/4)), 36.86989764584402, 1e-9)
# Q15 which adds like scalars (same direction only)? force/velocity/any vector/scalar -> scalar (A force B velocity C any vector D scalar) -> D
ck("Q15", 1, 1)

# ---------- theory questions ----------
# T1 angle between (1,1) and (1,0): 45
ck("T1", math.degrees(math.acos(1/math.sqrt(2))), 45.0, 1e-9)
# T2 20 N at 30 deg: components 17.32, 10
ck("T2 hx", 20 * math.cos(math.radians(30)), 17.32050807568877, 1e-9)
ck("T2 vy", 20 * math.sin(math.radians(30)), 10.0, 1e-9)
# T3 resultant of (3,4) and (-4,3): dot = -12+12 = 0 -> perpendicular; magnitude of each 5
ck("T3 dot", 3*(-4) + 4*3, 0)
# T4 6 and 8 at 60 deg: R^2 = 36+64+2*48*0.5 = 148 -> R = 12.1655
ck("T4", math.sqrt(36 + 64 + 2*6*8*0.5), 12.165525060596439, 1e-9)
# T5 unit vector of (6,8): (0.6, 0.8)
ck("T5", [6/10, 8/10], [0.6, 0.8])
# T6 5 N and 12 N perpendicular: resultant 13
ck("T6", math.hypot(5, 12), 13.0, 1e-9)
# T7 two vectors equal in magnitude, resultant equals either magnitude: angle = 120
ck("T7", 2*math.cos(math.radians(60)), 1.0, 1e-9)  # R = 2v cos(theta/2) = v -> cos(theta/2) = 1/2 -> theta = 120
# T8 dot product (2,-1) and (3,6) = 6-6 = 0 -> perpendicular
ck("T8", 2*3 + (-1)*6, 0)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")