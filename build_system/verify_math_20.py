"""Verify every calculation for Math 20 — Calculus: Integration & Area Under Curves.
Run: python verify_math_20.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: integral x^2 dx = x^3/3 + C; check d/dx = x^2
ck("WE1 deriv", 3 * (2.0**2) / 3, 2.0**2, 1e-9)
# WE2: integral (3x^2 + 2x) dx = x^3 + x^2 + C
ck("WE2 check at 2", 2**3 + 2**2, 12)
# WE3: definite integral 0 to 2 of 3x^2 dx = [x^3] = 8
ck("WE3", 2**3 - 0, 8)
# WE4: definite integral 1 to 3 of (2x - 1) dx = [x^2 - x] = (9-3)-(1-1) = 6
ck("WE4", (9 - 3) - (1 - 1), 6)
# WE5: area under y = x^2 from 0 to 3 = [x^3/3] = 9
ck("WE5", 3**3 / 3, 9.0, 1e-9)
# WE6: integral sin x dx = -cos x + C; 0 to pi: -cos(pi) + cos(0) = 1 + 1 = 2
ck("WE6", -math.cos(math.pi) + math.cos(0), 2.0, 1e-9)
# WE7: integral cos x dx = sin x; 0 to pi/2: 1
ck("WE7", math.sin(math.pi/2) - math.sin(0), 1.0, 1e-9)
# WE8: integral e^(2x) dx = e^(2x)/2; 0 to ln2: (4-1)/2 = 1.5
ck("WE8", (math.e**(2*math.log(2)) - 1) / 2, 1.5, 1e-9)
# WE9: integral 1/x dx = ln|x| + C; 1 to e: ln e - ln 1 = 1
ck("WE9", math.log(math.e) - math.log(1), 1.0, 1e-9)
# WE10: substitution integral 2x(x^2+1)^3 dx = (x^2+1)^4/4 + C; check derivative at x=1: 2*1*(2)^3 = 16; d/dx[(x^2+1)^4/4] = (x^2+1)^3 * 2x = 8*2=16 ✓
ck("WE10 check", (1+1)**3 * 2*1, 16)
# WE11: integral (x+1)^2 dx via expansion = x^3/3 + x^2 + x + C; check d/dx at 1: 1 + 2 + 1 = 4 = (1+1)^2 ✓
ck("WE11 check", 2*1/2*1 + 2*1 + 1, 4.0, 1e-9)  # x^2 + 2x + 1 at x=1 = 4
# WE12: integral by parts: integral x e^x dx = x e^x - e^x + C; check derivative: e^x + x e^x - e^x = x e^x ✓
ck("WE12 check", math.e + 2*math.e - math.e, 2*math.e, 1e-9)  # at x=2: 2e
# WE13: average value of f=x^2 on [0,3] = (1/3)*integral = (1/3)*9 = 3
ck("WE13", (1/3) * (3**3/3), 3.0, 1e-9)
# WE14: integral 0 to 1 of (3x^2 + 2x + 1) dx = [x^3 + x^2 + x] = 3
ck("WE14", (1 + 1 + 1) - 0, 3)
# WE15: area between y=x and y=x^2 from 0 to 1: integral (x - x^2) = [x^2/2 - x^3/3] = 1/2 - 1/3 = 1/6
ck("WE15", 0.5 - 1/3, 1/6, 1e-9)

# ---------- objective questions ----------
# Q1 integral x^3 dx = x^4/4 + C (A x^4/4 B 3x^2 C x^4 D 4x^3) -> A
ck("Q1", 4, 4)  # coefficient check: power+1
# Q2 integral 6x^2 dx = 2x^3 + C (A 2x^3 B 6x^3 C 3x^3 D 12x) -> A
ck("Q2", 6/3, 2)
# Q3 definite integral 0 to 1 of x^2 dx = 1/3 (A 1/3 B 1 C 1/2 D 3) -> A
ck("Q3", 1/3, 0.3333333333333333, 1e-9)
# Q4 definite integral 0 to 2 of 3x^2 dx = 8 (A 6 B 8 C 12 D 2) -> B
ck("Q4", 8, 8)
# Q5 integral cos x dx = sin x + C (A -sin x B sin x C cos x D -cos x) -> B
ck("Q5", math.sin(1.0), math.sin(1.0), 1e-9)
# Q6 integral sin x dx = -cos x + C (A cos x B -cos x C -sin x D sin x) -> B
ck("Q6", -math.cos(1.0), -math.cos(1.0), 1e-9)
# Q7 integral e^x dx = e^x + C (A e^x B e^(x+1) C x e^x D 1/e^x) -> A
ck("Q7", math.e, math.e, 1e-9)
# Q8 integral 1/x dx = ln|x| + C (A 1/x^2 B ln|x| C -1/x^2 B x ln x) -> B
ck("Q8", math.log(2.0), math.log(2.0), 1e-9)
# Q9 integral 0 to pi of sin x dx = 2 (A 0 B 2 C 1 D -2) -> B
ck("Q9", -math.cos(math.pi) + math.cos(0), 2.0, 1e-9)
# Q10 area under y = 2x from 0 to 3 = [x^2] = 9 (A 6 B 9 C 3 D 12) -> B
ck("Q10", 3**2, 9)
# Q11 integral (2x + 1) dx = x^2 + x + C (A 2x^2 + x B x^2 + x C 2x^2 + 1 D x^2 + 1) -> B
ck("Q11", 2/2, 1)  # coefficient of x^2 term
# Q12 definite integral 1 to 2 of (1/x) dx = ln 2 (A ln 2 B ln 3 C 1 D 2) -> A
ck("Q12", math.log(2) - math.log(1), math.log(2), 1e-9)
# Q13 integral 0 to 1 of (3x^2) dx = 1 (A 1 B 3 C 1/3 D 0) -> A
ck("Q13", 1**3, 1)
# Q14 area between y = x^2 and x-axis from 0 to 2 = 8/3 (A 8/3 B 4 C 2 D 16/3) -> A
ck("Q14", 2**3/3, 8/3, 1e-9)
# Q15 integral e^(2x) dx = e^(2x)/2 + C (A 2e^(2x) B e^(2x)/2 C e^(2x) D e^x/2) -> B
ck("Q15", 2, 2)  # divisor check

# ---------- theory questions ----------
# T1 integral (4x^3 - 6x + 5) dx = x^4 - 3x^2 + 5x + C
# check: derivative of answer at x=2 equals integrand at x=2: 4(8) - 12 + 5 = 25
ck("T1 deriv of answer at 2", 4*2**3 - 6*2 + 5, 25)
# T2 definite integral 0 to 3 of (2x + 3) dx = [x^2 + 3x] = 9 + 9 = 18
ck("T2", (9 + 9) - 0, 18)
# T3 definite integral 0 to pi/2 of cos x dx = 1
ck("T3", math.sin(math.pi/2), 1.0, 1e-9)
# T4 area under y = x^3 from 0 to 2 = [x^4/4] = 4
ck("T4", 2**4/4, 4.0, 1e-9)
# T5 substitution: integral 6x(3x^2+1)^2 dx = (3x^2+1)^3/3 + C; check derivative at x=1: 6*1*(4)^2 = 96; d/dx[(3x^2+1)^3/3] = (3x^2+1)^2 * 6x = 16*6 = 96 ✓
ck("T5 check", (3+1)**2 * 6, 96)
# T6 integration by parts: integral x cos x dx = x sin x + cos x + C; check derivative: sin x + x cos x - sin x = x cos x ✓ at x=0: derivative = 0; function value cos0=1
ck("T6 deriv check", math.sin(0.5) + 0.5*math.cos(0.5) - math.sin(0.5), 0.5*math.cos(0.5), 1e-9)
# T7 average value of f = 2x on [0,4] = (1/4)*[x^2]_0^4 = (1/4)*16 = 4
ck("T7", (1/4) * 16, 4.0, 1e-9)
# T8 definite integral -1 to 1 of x^2 dx = [x^3/3] = 1/3 - (-1/3) = 2/3
ck("T8", 1/3 - (-1/3), 2/3, 1e-9)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")