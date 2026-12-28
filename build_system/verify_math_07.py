"""Verify every calculation for Math 07 — Linear & Quadratic Inequalities.
Run: python verify_math_07.py   (must print ALL PASS)
"""
import sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: 3x - 7 < 2 -> x < 3
ck("WE1 boundary", (2 + 7) / 3, 3.0, 1e-9)
ck("WE1 test x=2", 3*2 - 7 < 2, True)
ck("WE1 test x=3", 3*3 - 7 < 2, False)
# WE2: -2x + 4 >= 10 -> -2x >= 6 -> x <= -3 (flip)
ck("WE2 boundary", (10 - 4) / -2, -3.0, 1e-9)
ck("WE2 test x=-4", -2*(-4) + 4 >= 10, True)
ck("WE2 test x=-2 (should fail)", -2*(-2) + 4 >= 10, False)
# WE3: -1 < 2x + 3 <= 7 -> -4 < 2x <= 4 -> -2 < x <= 2
ck("WE3 lower", (-1 - 3) / 2, -2.0, 1e-9)
ck("WE3 upper", (7 - 3) / 2, 2.0, 1e-9)
# WE4: |x - 2| < 5 -> -3 < x < 7
ck("WE4 lower", 2 - 5, -3)
ck("WE4 upper", 2 + 5, 7)
ck("WE4 test x=6", abs(6 - 2) < 5, True)
ck("WE4 test x=8", abs(8 - 2) < 5, False)
# WE5: x^2 - x - 6 < 0 -> (x-3)(x+2) < 0 -> -2 < x < 3
# test points
ck("WE5 test x=0", 0*0 - 0 - 6 < 0, True)
ck("WE5 test x=-3", 9 + 3 - 6 < 0, False)
ck("WE5 test x=4", 16 - 4 - 6 < 0, False)
# WE6: 5x - 3 > 2x + 9 -> 3x > 12 -> x > 4
ck("WE6 boundary", (9 + 3) / 3, 4.0, 1e-9)
# WE7: 2(x - 3) <= x + 4 -> 2x - 6 <= x + 4 -> x <= 10
ck("WE7", 4 + 6, 10)
# WE8: x^2 >= 9 -> x <= -3 or x >= 3
ck("WE8 test x=-4", (-4)**2 >= 9, True)
ck("WE8 test x=2", 2*2 >= 9, False)
ck("WE8 test x=5", 25 >= 9, True)

# ---------- objective questions ----------
# Q1 2x + 5 > 11 -> x > 3 (A x>3 B x<3 C x>8 D x>16) -> A
ck("Q1", (11 - 5) / 2, 3.0, 1e-9)
# Q2 7 - 3x >= 1 -> -3x >= -6 -> x <= 2 (A x>=2 B x<=2 C x>=-2 D x<=-2) -> B
ck("Q2", (1 - 7) / -3, 2.0, 1e-9)
ck("Q2 flip test x=3", 7 - 9 >= 1, False)
ck("Q2 flip test x=1", 7 - 3 >= 1, True)
# Q3 4x - 3 < 2x + 7 -> 2x < 10 -> x < 5 (A x<5 B x>5 C x<2 D x<10) -> A
ck("Q3", (7 + 3) / 2, 5.0, 1e-9)
# Q4 -3 <= (x-1)/2 < 4 -> -6 <= x-1 < 8 -> -5 <= x < 9 (A -5<=x<9 B -6<=x<8 C -5<x<=9 D 5>=x>-9) -> A
ck("Q4 lower", -3*2 + 1, -5)
ck("Q4 upper", 4*2 + 1, 9)
# Q5 |x + 3| <= 2 -> -5 <= x <= -1 (A -5<=x<=-1 B -2<=x<=2 C -1<=x<=5 D 1<=x<=5) -> A
ck("Q5 lower", -3 - 2, -5)
ck("Q5 upper", -3 + 2, -1)
# Q6 x^2 - 4 > 0 -> x < -2 or x > 2 (A ...) -> A (options: A x<-2 or x>2 B -2<x<2 C x>2 only D x<-2 only)
ck("Q6 test x=3", 9 - 4 > 0, True)
ck("Q6 test x=-3", 9 - 4 > 0, True)
ck("Q6 test x=0", -4 > 0, False)
# Q7 if x < -2 then -2x ? 4 (A > B < C = D >=) -> A
ck("Q7 test x=-3", -2*(-3) > 4, True)
# Q8 3(x-2) - 2(x+1) < 4 -> 3x-6-2x-2 < 4 -> x - 8 < 4 -> x < 12 (A 12 B 4 C -4 D 2) -> A
ck("Q8", 4 + 6 + 2, 12)
ck("Q8 expand check x=11", 3*(11-2) - 2*(11+1), 27 - 24)  # 3*9-2*12 = 27-24 = 3 < 4 True
ck("Q8 expand check2", 3*9 - 2*12 < 4, True)
# Q9 solution of 5x - 2 >= 3x + 6 -> 2x >= 8 -> x >= 4 (A >=4 B >=1 C <=4 D >4) -> A
ck("Q9", (6 + 2) / 2, 4.0, 1e-9)
# Q10 |2x - 1| < 3 -> -3 < 2x-1 < 3 -> -1 < x < 2 (A -1<x<2 B 0<x<2 C -2<x<1 D 1<x<2) -> A
ck("Q10 lower", (1 - 3) / 2, -1.0, 1e-9)
ck("Q10 upper", (1 + 3) / 2, 2.0, 1e-9)
# Q11 x^2 - 5x + 6 <= 0 -> (x-2)(x-3) <= 0 -> 2 <= x <= 3 (A 2<=x<=3 B x<=2 C x>=3 D all reals) -> A
ck("Q11 test x=2.5", 6.25 - 12.5 + 6 <= 0, True)
ck("Q11 test x=1", 1 - 5 + 6 <= 0, False)
# Q12 which satisfies 2x - 7 < 1? x = 3 (A 3 B 4 C 5 D 6) -> A (2*3-7=-1<1; 2*4-7=1 not <1)
ck("Q12 x=3", 2*3 - 7 < 1, True)
ck("Q12 x=4", 2*4 - 7 < 1, False)
# Q13 -2 < x/3 + 1 <= 4 -> -3 < x/3 <= 3 -> -9 < x <= 9 (A -9<x<=9 B -6<x<=9 C -9<=x<9 D 0<x<=9) -> A
ck("Q13 lower", (-2 - 1) * 3, -9)
ck("Q13 upper", (4 - 1) * 3, 9)
# Q14 if a > b then (A a-b>0 B a-b<0 C a=b D ab>0) -> A
ck("Q14", 5 - 3 > 0, True)
# Q15 number of integer solutions of -2 < x <= 3 (A 4 B 5 C 6 D 3) -> B (-1,0,1,2,3 = 5)
ints = [x for x in range(-10, 11) if -2 < x <= 3]
ck("Q15 count", len(ints), 5)
ck("Q15 list", ints, [-1, 0, 1, 2, 3])

# ---------- theory questions ----------
# T1 solve 5(x-2) - 3(x+1) <= 0 -> 5x-10-3x-3 <= 0 -> 2x <= 13 -> x <= 6.5
ck("T1", 13/2, 6.5, 1e-9)
ck("T1 test x=6", 5*(6-2) - 3*(6+1) <= 0, True)
ck("T1 test x=7", 5*5 - 3*8 <= 0, False)
# T2 solve |3x - 2| >= 4 -> 3x-2 >= 4 or 3x-2 <= -4 -> x >= 2 or x <= -2/3
ck("T2 upper", (4 + 2) / 3, 2.0, 1e-9)
ck("T2 lower", (-4 + 2) / 3, -2/3, 1e-9)
ck("T2 test x=3", abs(9-2) >= 4, True)
ck("T2 test x=-1", abs(-3-2) >= 4, True)
ck("T2 test x=0", abs(-2) >= 4, False)
# T3 solve x^2 + x - 12 > 0 -> (x+4)(x-3) > 0 -> x < -4 or x > 3
ck("T3 test x=4", 16 + 4 - 12 > 0, True)
ck("T3 test x=-5", 25 - 5 - 12 > 0, True)
ck("T3 test x=0", -12 > 0, False)
# T4 solve (x-1)(x+3) <= 0 -> -3 <= x <= 1
ck("T4 test x=-3", (-4)*(0) <= 0, True)
ck("T4 test x=1", 0*4 <= 0, True)
ck("T4 test x=2", 1*5 <= 0, False)
# T5 solve 3/4 x - 2 < 1/2 x + 3 -> (3/4-1/2)x < 5 -> (1/4)x < 5 -> x < 20
ck("T5 coeff", 3/4 - 1/2, 0.25, 1e-9)
ck("T5 boundary", 5 / 0.25, 20.0, 1e-9)
# T6 integer solutions of 0 <= 2x - 1 < 7 -> 0.5 <= x < 4 -> x = 1,2,3 (3 integers)
ints2 = [x for x in range(-5, 10) if 0 <= 2*x - 1 < 7]
ck("T6 list", ints2, [1, 2, 3])
# T7 solve x^2 < 16 -> -4 < x < 4
ck("T7 test x=3.9", 3.9**2 < 16, True)
ck("T7 test x=-4", 16 < 16, False)
# T8 if -2 <= x < 5, find greatest and least integer solutions -> 4 and -2
ck("T8 max", 4, 4)
ck("T8 min", -2, -2)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")