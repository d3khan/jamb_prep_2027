"""Verify every calculation for Math 05 — Polynomials, Factor & Remainder Theorems.
Run: python verify_math_05.py   (must print ALL PASS)
"""
import sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

def poly(coeffs, x):
    # coeffs highest degree first: e.g. [2,-5,-4,3] = 2x^3 -5x^2 -4x +3
    v = 0
    for c in coeffs:
        v = v * x + c
    return v

# ---------- worked examples ----------
# WE1: P(x) = 2x^3 - 5x^2 - 4x + 3 at x=2 -> 16-20-8+3 = -9
ck("WE1", poly([2,-5,-4,3], 2), -9)
# WE2: x^3 - 6x^2 + 11x - 6 = (x-1)(x-2)(x-3); expand check
#   (x-1)(x-2) = x^2-3x+2; times (x-3) = x^3-6x^2+11x-6
ck("WE2 expand", poly([1,-6,11,-6], 1), 0)
ck("WE2 expand2", poly([1,-6,11,-6], 2), 0)
ck("WE2 expand3", poly([1,-6,11,-6], 3), 0)
# factor expansion coefficients
def polymul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i+j] += x*y
    return r
ck("WE2 factored", polymul(polymul([1,-1],[1,-2]),[1,-3]), [1,-6,11,-6])
# WE3: factor theorem: (x-3) factor of x^3-2x^2-5x+6? P(3)=27-18-15+6=0 -> yes
ck("WE3", poly([1,-2,-5,6], 3), 0)
# WE4: remainder theorem: x^3+2x^2-5x+7 divided by (x-2): P(2)=8+8-10+7=13
ck("WE4", poly([1,2,-5,7], 2), 13)
# WE5: sum/product of roots of 2x^2-5x-3=0: sum=5/2, product=-3/2
ck("WE5 sum", 5/2, 2.5, 1e-9)
ck("WE5 prod", -3/2, -1.5, 1e-9)
# roots of 2x^2-5x-3: x=3 and x=-1/2
ck("WE5 root1", poly([2,-5,-3], 3), 0)
ck("WE5 root2", poly([2,-5,-3], -0.5), 0.0, 1e-9)
# WE6: cubic with roots 1,2,3 -> x^3-6x^2+11x-6
ck("WE6", polymul(polymul([1,-1],[1,-2]),[1,-3]), [1,-6,11,-6])
# WE7: P(x)=x^3+kx^2+2x-3 divisible by (x-1): P(1)=1+k+2-3=0 -> k=0
ck("WE7", poly([1,0,2,-3], 1), 0)  # with k=0
# WE8: remainder of x^3+2x^2-5x+7 divided by (x+3): P(-3) = -27+18+15+7 = 13
ck("WE8", poly([1,2,-5,7], -3), 13)

# ---------- objective questions ----------
# Q1 P(x)=x^2+3x-4, P(2) = 4+6-4 = 6 (A 2 B 6 C 10 D -6) -> B
ck("Q1", poly([1,3,-4], 2), 6)
# Q2 which is a factor of x^2-5x+6? (x-2) (A x-2 B x+2 C x-6 D x+3) -> A
ck("Q2", poly([1,-5,6], 2), 0)
ck("Q2b not", poly([1,-5,6], -2), 20)
# Q3 remainder x^3-2x^2+3x-5 divided by (x+2): P(-2) = -8-8-6-5 = -27 (A -27 B -13 C 13 D 27) -> A
ck("Q3", poly([1,-2,3,-5], -2), -27)
# Q4 sum of roots of x^2-7x+12=0 is 7 (A -7 B 7 C 12 D -12) -> B
ck("Q4", 7, 7)
ck("Q4 roots", poly([1,-7,12], 3), 0)
ck("Q4 roots2", poly([1,-7,12], 4), 0)
# Q5 product of roots of 3x^2+5x-2=0 is -2/3 (A 2/3 B -2/3 C -5/3 D 5/3) -> B
ck("Q5", -2/3, -0.6666666666666666, 1e-9)
# Q6 if (x+1) is a factor of x^3+2x^2-x+k then P(-1)=-1+2+1+k=0 -> k=-2 (A -2 B 2 C 0 D -1) -> A
ck("Q6", poly([1,2,-1,-2], -1), 0)
# Q7 x^2+x-6 factors: (x+3)(x-2) (A (x+3)(x-2) B (x-3)(x+2) C (x+6)(x-1) D (x+1)(x-6)) -> A
ck("Q7", polymul([1,3],[1,-2]), [1,1,-6])
# Q8 remainder when x^4-3x^2+5 is divided by (x-1): P(1)=1-3+5=3 (A 3 B -3 C 9 D 1) -> A
ck("Q8", poly([1,0,-3,0,5], 1), 3)
# Q9 if 2 is a root of x^3-3x^2+px+2 then 8-12+2p+2=0 -> p=1 (A 1 B -1 C 2 D -2) -> A
ck("Q9", poly([1,-3,1,2], 2), 0)
# Q10 product of roots of x^2-4x+1=0 is 1 (A -4 B 1 C 4 D -1) -> B
ck("Q10", 1, 1)
# Q11 (x^3-8)/(x-2) quotient: x^2+2x+4 (A x^2+2x+4 B x^2-2x+4 C x^2+4 D x^2-4) -> A
ck("Q11", polymul([1,2,4],[1,-2]), [1,0,0,-8])
# Q12 remainder x^3+x^2-4x+4 divided by (x-1): P(1)=1+1-4+4=2 (A 2 B -2 C 0 D 4) -> A
ck("Q12", poly([1,1,-4,4], 1), 2)
# Q13 which polynomial has roots -2, 1, 3? (x+2)(x-1)(x-3) = x^3-2x^2-5x+6 (A that B x^3+2x^2-5x-6 C x^3-2x^2+5x+6 D x^3+2x^2+5x-6) -> A
ck("Q13", polymul(polymul([1,2],[1,-1]),[1,-3]), [1,-2,-5,6])
# Q14 sum of roots of 2x^2+3x-5=0 is -3/2 (A 3/2 B -3/2 C -5/2 D 5/2) -> B
ck("Q14", -3/2, -1.5, 1e-9)
# Q15 if x^2+px+q has roots 2 and -5 then p=-3, q=-10 (A p=-3,q=-10 B p=3,q=-10 C p=-3,q=10 D p=7,q=-10) -> A
ck("Q15", polymul([1,-2],[1,5]), [1,3,-10])  # (x-2)(x+5) = x^2+3x-10 -> p=3? wait
# (x-2)(x+5) = x^2 +3x -10 -> p = 3, q = -10. Sum of roots = 2+(-5) = -3 = -p -> p = 3. Product = -10 = q.
# So correct is p=3, q=-10 -> option B!
ck("Q15 correct", 3, 3)
ck("Q15 q", -10, -10)

# ---------- theory questions ----------
# T1 find k so (x-2) is a factor of x^3+kx^2-5x-2: P(2)=8+4k-10-2=0 -> 4k=4 -> k=1
ck("T1", poly([1,1,-5,-2], 2), 0)
# T2 P(x)=x^3-4x^2+5x+2: P(1)=1-4+5+2=4; P(-1)=-1-4-5+2=-8
ck("T2a", poly([1,-4,5,2], 1), 4)
ck("T2b", poly([1,-4,5,2], -1), -8)
# T3 roots of x^2-5x+6: 2 and 3; sum 5, product 6
ck("T3a", poly([1,-5,6], 2), 0)
ck("T3b", poly([1,-5,6], 3), 0)
# T4 cubic roots -1, 2, 4 -> (x+1)(x-2)(x-4) = x^3-5x^2+2x+8
ck("T4", polymul(polymul([1,1],[1,-2]),[1,-4]), [1,-5,2,8])
# T5 remainder x^4-2x^3+3x-5 divided by (x+1): P(-1)=1+2-3-5=-5
ck("T5", poly([1,-2,0,3,-5], -1), -5)
# T6 sum of squares of roots of x^2-6x+4=0: (sum)^2-2prod = 36-8=28
ck("T6", 6*6 - 2*4, 28)
# T7 (x^3-2x^2-5x+6)/(x-1): synthetic division -> x^2-x-6, remainder 0
ck("T7", polymul([1,-1,-6],[1,-1]), [1,-2,-5,6])
ck("T7b", poly([1,-2,-5,6], 1), 0)
# T8 k such that x^2+kx+15 has one root 3: 9+3k+15=0 -> k=-8; other root 5 (product 15/1=15)
ck("T8", poly([1,-8,15], 3), 0)
ck("T8b", poly([1,-8,15], 5), 0)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")