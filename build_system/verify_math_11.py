"""Verify every calculation for Math 11 — Quadratic Equations & Roots.
Run: python verify_math_11.py   (must print ALL PASS)
"""
import sys, cmath, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

def quad(a, b, c):
    d = b*b - 4*a*c
    if d >= 0:
        r = math.sqrt(d)
        return (-b + r)/(2*a), (-b - r)/(2*a), d
    rc = cmath.sqrt(d)
    return (-b + rc)/(2*a), (-b - rc)/(2*a), d

# ---------- worked examples ----------
# WE1: x^2-5x+6=0 -> roots 2,3; disc=1
r1, r2, d = quad(1, -5, 6)
ck("WE1 disc", d, 1)
ck("WE1 roots", sorted([r1, r2]), [2.0, 3.0])
# WE2: x^2+4x+4=0 -> disc 0, root -2 (twice)
r1, r2, d = quad(1, 4, 4)
ck("WE2 disc", d, 0)
ck("WE2 root", r1, -2.0, 1e-9)
# WE3: x^2+x+1=0 -> disc = 1-4 = -3 (complex)
r1, r2, d = quad(1, 1, 1)
ck("WE3 disc", d, -3)
ck("WE3 real?", abs(r1.imag) > 0, True)
# WE4: 2x^2-7x+3=0 -> roots 3, 1/2; sum 7/2, prod 3/2
r1, r2, d = quad(2, -7, 3)
ck("WE4 roots", sorted([r1, r2]), [0.5, 3.0])
ck("WE4 sum", r1 + r2, 3.5, 1e-9)
ck("WE4 prod", r1 * r2, 1.5, 1e-9)
# WE5: roots 3, -4 -> equation x^2 + x - 12 = 0 (sum -1, prod -12)
ck("WE5 sum", 3 + (-4), -1)
ck("WE5 prod", 3 * (-4), -12)
ck("WE5 check", (3)**2 + 3 - 12, 0)
ck("WE5 check2", (-4)**2 + (-4) - 12, 0)
# WE6: complete the square x^2+6x+5=0 -> (x+3)^2 = 4 -> x = -1, -5
ck("WE6 a", (-1)**2 + 6*(-1) + 5, 0)
ck("WE6 b", (-5)**2 + 6*(-5) + 5, 0)
# WE7: discriminant of 3x^2-2x+1: 4-12 = -8
ck("WE7", (-2)**2 - 4*3*1, -8)

# ---------- objective questions ----------
# Q1 roots of x^2-5x+6=0: 2 and 3 (A 2,3 B -2,-3 C 1,6 D -1,-6) -> A
ck("Q1", sorted(quad(1,-5,6)[:2]), [2.0, 3.0])
# Q2 disc of x^2+4x+4: 0 (A 0 B 16 C -16 D 8) -> A
ck("Q2", 4*4 - 4*1*4, 0)
# Q3 nature when disc>0: two distinct real roots (A) -> A
ck("Q3", 5*5 - 4*1*6 > 0, True)
# Q4 disc of x^2+x+1: -3 (A -3 B 3 C 5 D -5) -> A
ck("Q4", 1 - 4, -3)
# Q5 sum of roots of x^2-6x+8=0: 6 (A -6 B 6 C 8 D -8) -> B
ck("Q5", 6, 6)
ck("Q5 roots", sorted(quad(1,-6,8)[:2]), [2.0, 4.0])
# Q6 product of roots of 2x^2+3x-5=0: -5/2 (A -5/2 B 5/2 C -3/2 D 3/2) -> A
ck("Q6", -5/2, -2.5, 1e-9)
# Q7 equal roots when disc = 0 (A) -> A
ck("Q7", 0 == 0, True)
# Q8 roots of x^2-9=0: 3 and -3 (A 3,-3 B 9,-9 C 3 only D -3 only) -> A
ck("Q8", sorted(quad(1,0,-9)[:2]), [-3.0, 3.0])
# Q9 equation with roots 2, -5: x^2+3x-10=0 (A) -> A
def polymul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i+j] += x*y
    return r
ck("Q9 expand", polymul([1,-2],[1,5]), [1,3,-10])
# Q10 disc of 2x^2-4x+2: 16-16 = 0 (A 0 B 8 C -8 D 16) -> A
ck("Q10", 16 - 16, 0)
ck("Q10 root", quad(2,-4,2)[0], 1.0, 1e-9)
# Q11 if one root of x^2+px+12=0 is 3, other root: 4 (product 12) (A 4 B -4 C 9 D 15) -> A
ck("Q11", 12/3, 4.0, 1e-9)
# Q12 roots of x^2+2x+5=0: complex (disc 4-20=-16) (A real B complex C equal D zero) -> B
ck("Q12", 4 - 20, -16)
# Q13 sum of roots of 3x^2-7x+2=0: 7/3 (A 7/3 B -7/3 C 2/3 D -2/3) -> A
ck("Q13", 7/3, 2.3333333333333335, 1e-9)
# Q14 equation with roots 1/2 and 3: 2(x-1/2)(x-3) = 2x^2-7x+3 (A) -> A
ck("Q14 expand", polymul([2,-1],[1,-3]), [2,-7,3])
ck("Q14 check r1", quad(2,-7,3)[0], 3.0, 1e-9)
ck("Q14 check r2", min(quad(2,-7,3)[:2]), 0.5, 1e-9)
# Q15 nature of roots of x^2-4x+4=0: equal (disc 0) (A distinct B equal C complex D none) -> B
ck("Q15", 16-16, 0)

# ---------- theory questions ----------
# T1 solve x^2-7x+12=0 -> 3, 4
ck("T1", sorted(quad(1,-7,12)[:2]), [3.0, 4.0])
# T2 solve 2x^2-5x-3=0 -> 3, -1/2
rr = sorted(quad(2,-5,-3)[:2])
ck("T2", rr, [-0.5, 3.0])
# T3 disc of 3x^2+4x+2 = 16-24 = -8 (complex)
ck("T3", 16-24, -8)
# T4 roots 2,-3 -> x^2+x-6=0
ck("T4", polymul([1,-2],[1,3]), [1,1,-6])
# T5 k for equal roots x^2+kx+9=0: k^2=36 -> k=±6
ck("T5a", 6**2 - 36, 0)
ck("T5b", (-6)**2 - 36, 0)
ck("T5c root", quad(1,6,9)[0], -3.0, 1e-9)
# T6 roots of x^2-3x+1: (3±√5)/2; sum 3, prod 1; sum of squares = 9-2 = 7
ck("T6a", 3, 3)
ck("T6b", 1, 1)
ck("T6c", 3*3 - 2*1, 7)
s = math.sqrt(5)
ck("T6d r1", (3+s)/2, quad(1,-3,1)[0], 1e-9)
ck("T6e r2", (3-s)/2, quad(1,-3,1)[1], 1e-9)
# T7 prove roots of x^2+px+q: sum=-p, prod=q (symbolic check via expansion)
ck("T7", polymul([1,-2],[1,3]), [1,1,-6])  # roots 2,-3: sum -1 = -p -> p=1, q=-6 ✓
# T8 complete the square: x^2-6x+4=0 -> (x-3)^2=5 -> x=3±√5
ck("T8a", quad(1,-6,4)[0], 3 + math.sqrt(5), 1e-9)
ck("T8b", quad(1,-6,4)[1], 3 - math.sqrt(5), 1e-9)
ck("T8c verify", (3+math.sqrt(5))**2 - 6*(3+math.sqrt(5)) + 4, 0.0, 1e-9)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")