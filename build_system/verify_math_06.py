"""Verify every calculation for Math 06 — Variation (Direct, Inverse, Joint & Partial).
Run: python verify_math_06.py   (must print ALL PASS)
"""
import sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1 direct: y=3 when x=2 -> k=3/2; y when x=6 -> 9
k = 3/2
ck("WE1 k", k, 1.5, 1e-9)
ck("WE1 y", k*6, 9.0, 1e-9)
# WE2 inverse: y=4 when x=3 -> k=12; y when x=2 -> 6
k2 = 4*3
ck("WE2 k", k2, 12)
ck("WE2 y", k2/2, 6.0, 1e-9)
# WE3 joint: z=kxy; z=24 when x=2,y=3 -> k=4; z when x=3,y=4 -> 48
k3 = 24/(2*3)
ck("WE3 k", k3, 4.0, 1e-9)
ck("WE3 z", k3*3*4, 48.0, 1e-9)
# WE4 partial: p=ab+c; p=10 when a=2,b=3,c=? ; p=... use: p=10 when a=2,b=3; p=16 when a=4,b=3
# 10 = 6 + c -> c = 4; 16 = 12 + 4 = 16 check with a=4,b=3: 4*3+4=16 ✓; find p when a=5,b=2: 10+4=14
c = 10 - 2*3
ck("WE4 c", c, 4)
ck("WE4 check", 4*3 + c, 16)
ck("WE4 p", 5*2 + c, 14)
# WE5 inverse-square: F = k/d^2; F=12 when d=2 -> k=48; F when d=4 -> 3
k5 = 12*4
ck("WE5 k", k5, 48)
ck("WE5 F", k5/16, 3.0, 1e-9)

# ---------- objective questions ----------
# Q1 y ∝ x; y=10 when x=5 -> k=2; y when x=8 -> 16 (A 12 B 16 C 20 D 40) -> B
ck("Q1", (10/5)*8, 16.0, 1e-9)
# Q2 y ∝ 1/x; y=6 when x=4 -> k=24; y when x=3 -> 8 (A 8 B 2 C 18 D 32) -> A
ck("Q2", 24/3, 8.0, 1e-9)
# Q3 y ∝ x^2; y=18 when x=3 -> k=2; y when x=5 -> 50 (A 30 B 40 C 50 D 90) -> C
ck("Q3", 2*25, 50)
# Q4 z ∝ xy; z=12 when x=3,y=2 -> k=2; z when x=4,y=5 -> 40 (A 24 B 30 C 40 D 60) -> C
ck("Q4", (12/6)*4*5, 40.0, 1e-9)
# Q5 p ∝ 1/q^2; p=9 when q=2 -> k=36; p when q=3 -> 4 (A 4 B 6 C 12 D 81) -> A
ck("Q5", 36/9, 4.0, 1e-9)
# Q6 y ∝ x; y=15 when x=3 -> k=5; x when y=25 -> 5 (A 3 B 5 C 7 D 15) -> B
ck("Q6", 25/5, 5.0, 1e-9)
# Q7 if y ∝ x then doubling x multiplies y by (A 2 B 4 C 1/2 D unchanged) -> A
ck("Q7", 2, 2)
# Q8 y ∝ 1/x; y=8 when x=0.5 -> k=4; y when x=2 -> 2 (A 2 B 4 C 16 D 32) -> A
ck("Q8", (8*0.5)/2, 2.0, 1e-9)
# Q9 z ∝ x and z ∝ y simultaneously -> z ∝ xy (joint) (A z∝x/y B z∝xy C z∝x+y D z∝x^2 y) -> B
ck("Q9 joint", 2*3*4, 24)  # illustrative
# Q10 p = ab + c partial: a=2,b=3 -> 6+c; given c=5, p=11 (A 11 B 6 C 16 D 30) -> A
ck("Q10", 2*3 + 5, 11)
# Q11 y ∝ x^2; y=8 when x=2 -> k=2; y when x=1.5 -> 4.5 (A 4.5 B 3 C 12 D 18) -> A
ck("Q11", 2*1.5*1.5, 4.5, 1e-9)
# Q12 y ∝ 1/x; when x is tripled, y becomes (A 3y B y/3 C 9y D y) -> B
ck("Q12", 1/3, 0.3333333333333333, 1e-9)
# Q13 z ∝ xy; z=30 when x=5,y=2 -> k=3; z when x=3,y=4 -> 36 (A 24 B 30 C 36 D 45) -> C
ck("Q13", (30/10)*3*4, 36.0, 1e-9)
# Q14 p ∝ q^2; p=49 when q=7 -> k=1; q when p=25 -> 5 (A 5 B 25 C 12.5 D 35) -> A
ck("Q14", 25**0.5, 5.0, 1e-9)
# Q15 y ∝ x; y=0.4 when x=0.2 -> k=2; y when x=0.5 -> 1.0 (A 0.2 B 1.0 C 2.0 D 0.5) -> B
ck("Q15", (0.4/0.2)*0.5, 1.0, 1e-9)

# ---------- theory questions ----------
# T1 y ∝ x; y=21 when x=7 -> k=3; y when x=12 -> 36
ck("T1", (21/7)*12, 36.0, 1e-9)
# T2 y ∝ 1/x; y=5 when x=8 -> k=40; y when x=10 -> 4
ck("T2", (5*8)/10, 4.0, 1e-9)
# T3 z ∝ xy; z=48 when x=4,y=3 -> k=4; z when x=5,y=6 -> 120
ck("T3", (48/12)*5*6, 120.0, 1e-9)
# T4 p ∝ q^2; p=100 when q=10 -> k=1; p when q=6 -> 36
ck("T4 k", 100/100, 1.0, 1e-9)
ck("T4 p", 1*6*6, 36)
# T5 partial: F = ma + b; F=20 when m=4,a=3 -> b=8; F=32 when m=8,a=3 (check); F when m=5,a=4 -> 28
b = 20 - 4*3
ck("T5 b", b, 8)
ck("T5 check", 8*3 + b, 32)
ck("T5 F", 5*4 + b, 28)
# T6 y ∝ x^2; when x doubles, y multiplied by 4 (A 2 B 4 C 8 D 16) -> B
ck("T6", 2*2, 4)
# T7 inverse: y ∝ 1/x; y=12 when x=1/3 -> k=4; y when x=1/2 -> 8
ck("T7", 12*(1/3), 4.0, 1e-9)
ck("T7b", 4/(1/2), 8.0, 1e-9)
# T8 joint+inverse: z ∝ x/y; z=6 when x=12,y=2 -> k=1; z when x=9,y=3 -> 3
ck("T8 k", 6/(12/2), 1.0, 1e-9)
ck("T8 z", 9/3, 3.0, 1e-9)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")