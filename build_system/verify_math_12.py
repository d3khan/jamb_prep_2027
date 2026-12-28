"""Verify every calculation for Math 12 — Simultaneous Equations (Linear & Quadratic).
Run: python verify_math_12.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: 2x+3y=12, x-y=1 -> x=3, y=2
ck("WE1 eq1", 2*3 + 3*2, 12)
ck("WE1 eq2", 3 - 2, 1)
# WE2: x+y=5, xy=6 -> (2,3) or (3,2)
ck("WE2 a", 2 + 3, 5)
ck("WE2 b", 2*3, 6)
# WE3: y=x+1, x^2+y^2=5 -> (1,2), (-2,-1)
ck("WE3 a eq1", 1 + 1, 2)
ck("WE3 a eq2", 1 + 4, 5)
ck("WE3 b eq1", -2 + 1, -1)
ck("WE3 b eq2", 4 + 1, 5)
# WE4: elimination 3x+2y=16, 2x-2y=4 -> add: 5x=20 -> x=4; y=2
ck("WE4 eq1", 3*4 + 2*2, 16)
ck("WE4 eq2", 2*4 - 2*2, 4)
# WE5: substitution x=2y, x+y=9 -> 3y=9 -> y=3, x=6
ck("WE5 eq1", 6, 2*3)
ck("WE5 eq2", 6 + 3, 9)
# WE6: y=2x, x^2+y=... use y=x^2 and x+y=6 -> x^2+x-6=0 -> x=2,-3
ck("WE6 a", 2**2 + 2, 6)
ck("WE6 b", (-3)**2 + (-3), 6)
# WE7: 4x-3y=5, 8x-6y=10 (dependent: same line, infinite solutions)
ck("WE7 ratio", 8/4, 2.0, 1e-9)
ck("WE7 ratio2", 6/3, 2.0, 1e-9)
ck("WE7 ratio3", 10/5, 2.0, 1e-9)

# ---------- objective questions ----------
# Q1 x+y=10, x-y=2 -> x=6,y=4 (A 6,4 B 4,6 C 5,5 D 8,2) -> A
ck("Q1 eq1", 6+4, 10)
ck("Q1 eq2", 6-4, 2)
# Q2 2x+y=7, x+y=5 -> x=2,y=3 (A 2,3 B 3,2 C 1,5 D 7,0) -> A
ck("Q2 eq1", 2*2+3, 7)
ck("Q2 eq2", 2+3, 5)
# Q3 3x+2y=12, x=y -> x=y=12/5=2.4 (A 2.4,2.4 B 2,3 C 3,2 D 4,4) -> A
ck("Q3", 12/5, 2.4, 1e-9)
# Q4 x^2+y^2=25, y=x+1 -> (3,4),(-4,-3) (A 3,4 B 4,3 C 5,0 D 0,5) -> A
ck("Q4 a eq1", 9+16, 25)
ck("Q4 a eq2", 3+1, 4)
ck("Q4 b eq1", 16+9, 25)
ck("Q4 b eq2", -4+1, -3)
# Q5 5x-2y=4, 2x+2y=13 -> add: 7x=17 -> x=17/7? not clean. use 5x-2y=4, x+y=4: 5x-2(4-x)=4 -> 7x=12 -> no.
#   choose: 3x-2y=6, x+y=7 -> 3x-2(7-x)=6 -> 5x=20 -> x=4,y=3 (A 4,3 B 3,4 C 2,5 D 6,1) -> A
ck("Q5 eq1", 3*4-2*3, 6)
ck("Q5 eq2", 4+3, 7)
# Q6 y=x^2-1, y=3 -> x^2=4 -> x=±2 (A ±2 B 2 C -2 D 0) -> A
ck("Q6 a", 2**2-1, 3)
ck("Q6 b", (-2)**2-1, 3)
# Q7 if 2x+3y=12 and 4x+6y=24: dependent/infinite (A unique B infinite C none D x=0) -> B
ck("Q7", 4/2, 3/1.5, 1e-9)  # ratios equal: 4/2 = 2, 6/3 = 2, 24/12 = 2
ck("Q7 ratios", [4/2, 6/3, 24/12], [2.0, 2.0, 2.0])
# Q8 x+y=8, xy=12 -> (2,6),(6,2) (A 2,6 B 3,5 C 4,4 D 1,7) -> A
ck("Q8 a", 2+6, 8)
ck("Q8 b", 2*6, 12)
# Q9 4x+3y=24, x=3 -> y=4 (A 4 B 3 C 8 D 0) -> A
ck("Q9", (24-12)/3, 4.0, 1e-9)
# Q10 y=2x+1, y=x^2 -> x^2-2x-1=0 -> x=1±√2 (A 1±√2 B ±1 C 2,−1 D 0,1) -> A
ck("Q10 a", (1+math.sqrt(2))**2 - 2*(1+math.sqrt(2)) - 1, 0.0, 1e-9)
ck("Q10 b", (1-math.sqrt(2))**2 - 2*(1-math.sqrt(2)) - 1, 0.0, 1e-9)
# Q11 6x+4y=20, 3x+2y=10: same line (A unique B infinite C none D x=2,y=2 only) -> B
ck("Q11", [6/3, 4/2, 20/10], [2.0, 2.0, 2.0])
# Q12 x-y=3, x^2+y^2=9 -> y=x-3; x^2+(x-3)^2=9 -> 2x^2-6x=0 -> x=0,3 -> (0,-3),(3,0) (A (0,-3),(3,0) B (3,0),(0,3) C (1,-2),(2,-1) D none) -> A
ck("Q12 a", 0-(-3), 3)
ck("Q12 a2", 0+9, 9)
ck("Q12 b", 3-0, 3)
ck("Q12 b2", 9+0, 9)
# Q13 2x+5y=16, 3x-5y=4 -> add: 5x=20 -> x=4; y=(16-8)/5=1.6 (A 4,1.6 B 4,2 C 2,4 D 5,1) -> A
ck("Q13 eq1", 2*4+5*1.6, 16.0, 1e-9)
ck("Q13 eq2", 3*4-5*1.6, 4.0, 1e-9)
# Q14 parallel lines: 2x+3y=6, 2x+3y=12 (A unique B infinite C none D all points) -> C
ck("Q14", [2/2, 3/3], [1.0, 1.0])  # same LHS ratios, different RHS -> parallel
# Q15 y=x+2, xy=15 -> x(x+2)=15 -> x^2+2x-15=0 -> x=3,-5 -> (3,5),(-5,-3) (A (3,5),(-5,-3) B (5,3) C (3,-5) D none) -> A
ck("Q15 a", 3*5, 15)
ck("Q15 a2", 5-3, 2)
ck("Q15 b", (-5)*(-3), 15)
ck("Q15 b2", -3-(-5), 2)

# ---------- theory questions ----------
# T1 3x+2y=12, x-y=1 -> x=3,y=2... check: 9+4=13? no. 3*3+2*2=13 != 12. Fix: use 2x+3y=12? already WE1.
#   T1: 4x+3y=11, x-y=... choose clean: 2x+y=7, x+2y=8 -> x=2,y=3
ck("T1 eq1", 2*2+3, 7)
ck("T1 eq2", 2+2*3, 8)
# T2 x^2+y^2=16, x+y=4 -> y=4-x; x^2+(4-x)^2=16 -> 2x^2-8x=0 -> x=0,4 -> (0,4),(4,0)
ck("T2 a", 0+16, 16)
ck("T2 a2", 0+4, 4)
ck("T2 b", 16+0, 16)
ck("T2 b2", 4+0, 4)
# T3 y=2x-1, y=x^2+1 -> x^2-2x+2=0 -> D=4-8=-4 no real intersection
ck("T3 D", 4 - 8, -4)
# T4 5x-3y=9, 2x+y=11 -> y=11-2x; 5x-33+6x=9 -> 11x=42 -> x=42/11 not clean. choose: 3x+2y=12, 5x-2y=4 -> add 8x=16 -> x=2, y=3
ck("T4 eq1", 3*2+2*3, 12)
ck("T4 eq2", 5*2-2*3, 4)
# T5 x+y=10, x-y=4 -> x=7,y=3
ck("T5 eq1", 7+3, 10)
ck("T5 eq2", 7-3, 4)
# T6 y=x^2, 2x+y=3 -> x^2+2x-3=0 -> x=1,-3 -> (1,1),(-3,9)
ck("T6 a", 1**2, 1)
ck("T6 a2", 2*1+1, 3)
ck("T6 b", (-3)**2, 9)
ck("T6 b2", 2*(-3)+9, 3)
# T7 4x-2y=10, 2x-y=5 (same line: ratios 2,2,2) infinite
ck("T7", [4/2, 2/1, 10/5], [2.0, 2.0, 2.0])
# T8 xy=12, x+y=7 -> (3,4),(4,3)
ck("T8 a", 3*4, 12)
ck("T8 a2", 3+4, 7)
ck("T8 b", 4*3, 12)
ck("T8 b2", 4+3, 7)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")