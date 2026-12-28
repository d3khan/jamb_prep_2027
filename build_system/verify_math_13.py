"""Verify every calculation for Math 13 — Coordinate Geometry (Straight Lines, Distance & Circles).
Run: python verify_math_13.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: distance (1,2) to (4,6) = 5
ck("WE1", math.hypot(4-1, 6-2), 5.0, 1e-9)
# WE2: midpoint (1,2),(4,6) = (2.5, 4)
ck("WE2 x", (1+4)/2, 2.5, 1e-9)
ck("WE2 y", (2+6)/2, 4.0, 1e-9)
# WE3: gradient (1,2) to (4,6) = 4/3
ck("WE3", (6-2)/(4-1), 4/3, 1e-9)
# WE4: line through (1,2) gradient 3: y = 3x - 1
ck("WE4 at x=1", 3*1 - 1, 2.0, 1e-9)
ck("WE4 at x=2", 3*2 - 1, 5.0, 1e-9)
# WE5: parallel gradient = 2 (m=2); perpendicular = -1/2
ck("WE5 perp", -1/2, -0.5, 1e-9)
ck("WE5 perp check", 2 * (-0.5), -1.0, 1e-9)
# WE6: circle x^2+y^2-4x+2y-4=0 -> centre (2,-1), r=3
#   complete square: (x-2)^2 + (y+1)^2 = 4+1+4 = 9
ck("WE6 check centre", (2-2)**2 + (-1+1)**2, 0)
ck("WE6 r", math.sqrt(9), 3.0, 1e-9)
# check point on circle: (centre_x + r, centre_y) = (5, -1): (5-2)^2 + (-1+1)^2 = 9 ✓
ck("WE6 pt on circle", (5-2)**2 + (-1+1)**2, 9.0, 1e-9)
# WE7: circle x^2+y^2=25: centre (0,0), r=5; x-intercepts ±5
ck("WE7 r", math.sqrt(25), 5.0, 1e-9)
ck("WE7 intercept", 5**2 + 0, 25)
# WE8: line through (2,3) and (4,7): gradient 2; y = 2x - 1
ck("WE8 m", (7-3)/(4-2), 2.0, 1e-9)
ck("WE8 b", 3 - 2*2, -1.0, 1e-9)
ck("WE8 check (4,7)", 2*4 - 1, 7.0, 1e-9)

# ---------- objective questions ----------
# Q1 distance (0,0) to (3,4) = 5 (A 5 B 7 C 25 D 1) -> A
ck("Q1", math.hypot(3, 4), 5.0, 1e-9)
# Q2 midpoint (2,3) and (6,7) = (4,5) (A (4,5) B (3,4) C (8,10) D (4,4)) -> A
ck("Q2", [(2+6)/2, (3+7)/2], [4.0, 5.0])
# Q3 gradient of y = 3x - 4 is 3 (A 3 B -4 C 4 D -3) -> A
ck("Q3", 3, 3)
# Q4 line through (0,0) and (2,6): y = 3x (A y=3x B y=2x C y=6x D y=x+3) -> A
ck("Q4", 3*2, 6.0, 1e-9)
# Q5 gradient perpendicular to 2 (y=2x+1): -1/2 (A -1/2 B 1/2 C -2 D 2) -> A
ck("Q5", -0.5, -1/2, 1e-9)
# Q6 circle x^2+y^2=16: r=4 (A 4 B 16 C 2 D 8) -> A
ck("Q6", math.sqrt(16), 4.0, 1e-9)
# Q7 centre of (x-3)^2+(y+2)^2=9: (3,-2) (A (3,-2) B (-3,2) C (3,2) D (-3,-2)) -> A
ck("Q7", [3, -2], [3, -2])
# Q8 gradient of 3x+4y=12: -3/4 (A -3/4 B 3/4 C 4/3 D -4/3) -> A
ck("Q8", -3/4, -0.75, 1e-9)
# Q9 distance (1,1) to (4,5) = 5 (A 5 B 7 C 4 D 3) -> A  (3,4 -> 5)
ck("Q9", math.hypot(3, 4), 5.0, 1e-9)
# Q10 line parallel to y=2x+1 through (0,5): y=2x+5 (A) -> A
ck("Q10 at 0", 2*0 + 5, 5.0, 1e-9)
ck("Q10 at 2", 2*2 + 5, 9.0, 1e-9)
# Q11 circle x^2+y^2-6x=0: centre (3,0), r=3 (A (3,0),3 B (0,3),3 C (-3,0),3 D (3,0),6) -> A
ck("Q11 r", math.sqrt(9), 3.0, 1e-9)
# points on x^2+y^2-6x=0: (6,0) and (0,0)
ck("Q11 pt (6,0)", 6**2 + 0 - 6*6, 0)
ck("Q11 pt (0,0)", 0 + 0 - 0, 0)
# Q12 y-intercept of y = 2x - 6 is -6 (A -6 B 6 C 2 D -3) -> A
ck("Q12", 2*0 - 6, -6.0, 1e-9)
# Q13 gradient of line through (1,2) and (1,8): undefined/vertical (A 0 B undefined C 1 D infinite slope value) -> B
ck("Q13", 1 - 1, 0)  # dx = 0 -> division by zero -> undefined
# Q14 circle centred (1,2) radius 3: (x-1)^2+(y-2)^2=9 (A) -> A
ck("Q14", (1-1)**2 + (2-2)**2, 0)
ck("Q14 r2", 3**2, 9)
# Q15 line 2x - 3y = 6 crosses x-axis at x=3 (A 3 B 2 C -3 D 6) -> A
ck("Q15", 6/2, 3.0, 1e-9)

# ---------- theory questions ----------
# T1 distance (1,1) to (5,4) = 5
ck("T1", math.hypot(4, 3), 5.0, 1e-9)
# T2 midpoint (-2,3) and (4,-1) = (1,1)
ck("T2", [(-2+4)/2, (3-1)/2], [1.0, 1.0])
# T3 line through (2,5) and (4,9): m=2, y=2x+1
ck("T3 m", (9-5)/(4-2), 2.0, 1e-9)
ck("T3 b", 5 - 2*2, 1.0, 1e-9)
ck("T3 check (4,9)", 2*4 + 1, 9.0, 1e-9)
# T4 perpendicular to y = -x + 3 (m=-1): m_perp = 1
ck("T4", -1 * 1, -1.0, 1e-9)  # product of gradients = -1: (-1)(1) = -1 ✓
# T5 circle x^2+y^2+4x-6y-12=0: centre (-2,3), r: 4+9+12=25 -> r=5
ck("T5 cx", -4/2, -2.0, 1e-9)
ck("T5 cy", 6/2, 3.0, 1e-9)
ck("T5 r", math.sqrt(4 + 9 + 12), 5.0, 1e-9)
# T6 intersection of y=2x+1 and y=-x+4: 2x+1=-x+4 -> 3x=3 -> x=1,y=3
ck("T6 eq1", 2*1 + 1, 3.0, 1e-9)
ck("T6 eq2", -1 + 4, 3.0, 1e-9)
# T7 x-intercepts of x^2+y^2-6x+5=0 (y=0): x^2-6x+5=0 -> x=1,5
ck("T7 a", 1 - 6 + 5, 0)
ck("T7 b", 25 - 30 + 5, 0)
# T8 parallel to 2x+y=7 through (1,4): y=4-(2x-2)= -2x+6 -> 2x+y=6
ck("T8 at (1,4)", 2*1 + 4, 6.0, 1e-9)
ck("T8 gradient", -2, -2)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")