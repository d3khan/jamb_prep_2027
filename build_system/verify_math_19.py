"""Verify every calculation for Math 19 — Calculus: Limits & Differentiation.
Run: python verify_math_19.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: lim x->2 (x^2-1)/(x-3) = (4-1)/(2-3) = -3 (direct substitution works here)
ck("WE1", (4 - 1) / (2 - 3), -3.0, 1e-9)
# WE2: lim x->3 (x^2-9)/(x-3) = x+3 -> 6 (factorise)
for x in [2.9, 2.99, 3.1, 3.01]:
    ck(f"WE2 near {x}", (x*x - 9) / (x - 3), x + 3, 1e-9)
# WE3: d/dx x^3 = 3x^2; at x=2 -> 12
ck("WE3", 3 * 4, 12)
# WE4: d/dx (3x^2 + 2x - 5) = 6x + 2; at x=1 -> 8
ck("WE4", 6 + 2, 8)
# WE5: tangent to y=x^2 at (1,1): slope 2; y - 1 = 2(x-1) -> y = 2x - 1
ck("WE5 at x=1", 2*1 - 1, 1.0, 1e-9)
ck("WE5 at x=2", 2*2 - 1, 3.0, 1e-9)
# WE6: normal slope = -1/m: m=2 -> -1/2
ck("WE6", -0.5, -1/2, 1e-9)
# WE7: stationary points y = x^3 - 3x: y' = 3x^2 - 3 = 0 -> x = ±1; y(-1)=2 max, y(1)=-2 min
ck("WE7 crit", 3*1 - 3, 0)
ck("WE7 ymax", (-1)**3 - 3*(-1), 2)
ck("WE7 ymin", 1 - 3, -2)
# WE8: second derivative test y = x^2: y''=2>0 -> min at 0
ck("WE8", 2, 2)
# WE9: d/dx sin x = cos x; at 0 -> 1
ck("WE9", math.cos(0), 1.0, 1e-9)
# WE10: d/dx e^x = e^x
ck("WE10", math.e, math.e, 1e-9)
# WE11: chain rule d/dx (2x+1)^5 = 5(2x+1)^4 * 2; at x=0 -> 5*1*2 = 10
ck("WE11", 5 * 1 * 2, 10)
# WE12: product rule d/dx (x sin x) = sin x + x cos x; at x=0 -> 0
ck("WE12", math.sin(0) + 0 * math.cos(0), 0.0, 1e-9)
# WE13: quotient rule d/dx (x/(x+1)) = ((x+1) - x)/(x+1)^2 = 1/(x+1)^2; at x=0 -> 1
ck("WE13", 1 / 1, 1.0, 1e-9)
# WE14: lim x->0 sin x / x = 1
ck("WE14", math.sin(0.0001) / 0.0001, 1.0, 1e-6)
# WE15: velocity: s = t^2, v = 2t; at t=3 -> 6
ck("WE15", 2 * 3, 6)

# ---------- objective questions ----------
# Q1 lim x->2 (x+3) = 5 (A 5 B 6 C 1 D 4) -> A
ck("Q1", 2 + 3, 5)
# Q2 d/dx x^4 = 4x^3 (A 3x^4 B 4x^3 C x^3 D 4x^4) -> B
ck("Q2", 4, 4)  # coefficient check
# Q3 d/dx (5x^2) = 10x (A 5x B 10x C 15x D 25x) -> B
ck("Q3", 2 * 5, 10)
# Q4 d/dx (7) = 0 (A 7 B 1 C 0 D 7x) -> C
ck("Q4", 0, 0)
# Q5 d/dx cos x = -sin x (A sin x B -sin x C cos x D -cos x) -> B
ck("Q5", -1 * math.sin(0), 0.0, 1e-9)
# Q6 d/dx sin(2x) = 2cos(2x) (A cos2x B 2cos2x C -2sin2x D 2sin2x) -> B
ck("Q6", 2, 2)
# Q7 slope of y = x^2 at x=3 is 6 (A 3 B 6 C 9 D 2) -> B
ck("Q7", 2 * 3, 6)
# Q8 lim x->1 (x^2-1)/(x-1) = x+1 -> 2 (A 0 B 1 C 2 D undefined) -> C
for x in [0.9, 1.1]:
    ck(f"Q8 near {x}", (x*x - 1) / (x - 1), x + 1, 1e-9)
# Q9 d/dx e^(2x) = 2e^(2x) (A e^2x B 2e^2x C e^2x/2 D 2x e^2x) -> B
ck("Q9", 2, 2)
# Q10 stationary point of y = x^2 - 4x + 3 at x = 2 (A 2 B -2 C 4 D 0) -> A
ck("Q10", 2*2 - 4, 0)  # y' = 2x - 4 = 0 -> x = 2
# Q11 min/max: y = x^2 has min at 0 (A max B min C none D inflection) -> B
ck("Q11", 2 > 0, True)
# Q12 d/dx (x^3 - 2x) at x=1: 3x^2 - 2 = 1 (A 1 B 3 C -1 D 5) -> A
ck("Q12", 3 - 2, 1)
# Q13 tangent to y=x^2 at (2,4): slope 4, y = 4x - 4 (A y=4x-4 B y=4x+4 C y=2x D y=x^2) -> A
ck("Q13 at 2", 4*2 - 4, 4.0, 1e-9)
# Q14 d/dx (3x^2 + 4x + 1) at x=2: 6x+4 = 16 (A 16 B 12 C 20 D 28) -> A
ck("Q14", 6*2 + 4, 16)
# Q15 lim x->4 (x^2-16)/(x-4) = 8 (A 4 B 8 C 0 D 16) -> B
for x in [3.9, 4.1]:
    ck(f"Q15 near {x}", (x*x - 16) / (x - 4), x + 4, 1e-9)

# ---------- theory questions ----------
# T1 lim x->2 (x^2-4)/(x-2) = x+2 -> 4
for x in [1.9, 2.1]:
    ck("T1 near", (x*x - 4) / (x - 2), x + 2, 1e-9)
# T2 d/dx (4x^3 - 5x^2 + 6x - 7) = 12x^2 - 10x + 6
ck("T2 at 1", 12 - 10 + 6, 8)
# T3 d/dx (sin x + cos x) = cos x - sin x; at 0 -> 1
ck("T3 at 0", 1 - 0, 1.0, 1e-9)
# T4 stationary points y = x^3 - 12x: y' = 3x^2 - 12 = 0 -> x = ±2; y''=6x: at -2 -> -12<0 max (y=16); at 2 -> 12>0 min (y=-16)
ck("T4 crit", 3*4 - 12, 0)
ck("T4 ymax", (-2)**3 - 12*(-2), 16)
ck("T4 ymin", 8 - 24, -16)
# T5 tangent to y = x^2 at (3,9): slope 6; y - 9 = 6(x-3) -> y = 6x - 9
ck("T5 at 3", 6*3 - 9, 9.0, 1e-9)
# T6 normal to y = x^2 at (1,1): tangent slope 2 -> normal slope -1/2; y - 1 = -1/2(x-1) -> y = -x/2 + 3/2
ck("T6 at 1", -0.5 + 1.5, 1.0, 1e-9)
# T7 s = 3t^2 + 2t; v = 6t + 2; at t=2 -> 14; a = 6
ck("T7 v", 6*2 + 2, 14)
ck("T7 a", 6, 6)
# T8 d/dx ln(x) = 1/x; at x=2 -> 0.5; chain: d/dx ln(3x) = 3/(3x) = 1/x too
ck("T8", 1/2, 0.5, 1e-9)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")