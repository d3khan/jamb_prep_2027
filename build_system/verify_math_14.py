"""Verify every calculation for Math 14 — Trigonometry (Ratios, Special Angles, Identities & Equations).
Run: python verify_math_14.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

R3 = math.sqrt(3) / 2   # √3/2
R2 = math.sqrt(2) / 2   # √2/2

# ---------- worked examples ----------
# WE1: pi/3 rad = 60 deg
ck("WE1", math.pi / 3 * 180 / math.pi, 60.0, 1e-9)
# WE2: sin30=1/2, cos60=1/2, tan45=1
ck("WE2 sin30", math.sin(math.radians(30)), 0.5, 1e-9)
ck("WE2 cos60", math.cos(math.radians(60)), 0.5, 1e-9)
ck("WE2 tan45", math.tan(math.radians(45)), 1.0, 1e-9)
# WE3: sin^2+cos^2 = 1 at 30 deg
ck("WE3", math.sin(math.radians(30))**2 + math.cos(math.radians(30))**2, 1.0, 1e-9)
# WE4: sin theta = 1/2 -> theta = 30, 150 (in 0..360)
ck("WE4 a", math.sin(math.radians(30)), 0.5, 1e-9)
ck("WE4 b", math.sin(math.radians(150)), 0.5, 1e-9)
# WE5: law of sines: a/sinA = b/sinB; a=8, A=30, B=90? use a=10, A=30, b=? B=90 -> b = 10*sin90/sin30 = 20
ck("WE5", 10 * math.sin(math.radians(90)) / math.sin(math.radians(30)), 20.0, 1e-9)
# WE6: law of cosines: c^2 = a^2+b^2-2ab cosC; a=3,b=4,C=60 -> c^2 = 9+16-24(0.5)=13 -> c=√13≈3.6056
ck("WE6 c2", 9 + 16 - 2*3*4*0.5, 13.0, 1e-9)
ck("WE6 c", math.sqrt(13), 3.605551275463989, 1e-9)
# WE7: cos 2A = 1 - 2sin^2 A at A=30: 1-2(0.25)=0.5; cos60=0.5 ✓
ck("WE7", 1 - 2*(0.5**2), 0.5, 1e-9)
ck("WE7b", math.cos(math.radians(60)), 0.5, 1e-9)
# WE8: 1 - cos^2 = sin^2 at 45: 1 - 0.5 = 0.5 = sin^2 45 ✓
ck("WE8", 1 - math.cos(math.radians(45))**2, math.sin(math.radians(45))**2, 1e-9)

# ---------- objective questions ----------
# Q1 sin 30 = 1/2 (A 1/2 B √2/2 C √3/2 D 1) -> A
ck("Q1", math.sin(math.radians(30)), 0.5, 1e-9)
# Q2 cos 60 = 1/2 (A √3/2 B 1/2 C √2/2 D 0) -> B
ck("Q2", math.cos(math.radians(60)), 0.5, 1e-9)
# Q3 tan 45 = 1 (A 0 B 1/2 C 1 D √3) -> C
ck("Q3", math.tan(math.radians(45)), 1.0, 1e-9)
# Q4 sin^2 45 + cos^2 45 = 1 (A 0 B 1/2 C 1 D 2) -> C
ck("Q4", math.sin(math.radians(45))**2 + math.cos(math.radians(45))**2, 1.0, 1e-9)
# Q5 90 deg in radians = pi/2 (A pi/2 B pi/3 C pi/4 D pi) -> A
ck("Q5", math.radians(90), math.pi/2, 1e-9)
# Q6 sin theta = √3/2 -> theta = 60 (A 30 B 45 C 60 D 90) -> C
ck("Q6", math.sin(math.radians(60)), R3, 1e-9)
# Q7 cos 0 = 1 (A 0 B 1 C -1 D 1/2) -> B
ck("Q7", math.cos(0), 1.0, 1e-9)
# Q8 solutions of sin x = 1/2 in 0<=x<=360: 30, 150 (A 30,150 B 60,120 C 30 only D 150 only) -> A
ck("Q8a", math.sin(math.radians(30)), 0.5, 1e-9)
ck("Q8b", math.sin(math.radians(150)), 0.5, 1e-9)
# Q9 tan 60 = √3 (A 1/√3 B 1 C √3 D √2) -> C
ck("Q9", math.tan(math.radians(60)), math.sqrt(3), 1e-9)
# Q10 cos 90 = 0 (A 0 B 1 C -1 D 1/2) -> A
ck("Q10", math.cos(math.radians(90)), 0.0, 1e-9)
# Q11 sin^2 A + cos^2 A equals (A 0 B 1 C sinA D cosA) -> B
ck("Q11", math.sin(math.radians(23))**2 + math.cos(math.radians(23))**2, 1.0, 1e-9)
# Q12 2sin30cos30 = sin60 = √3/2 (A 1/2 B √3/2 C 1 D √2/2) -> B  (double angle)
ck("Q12", 2*0.5*math.cos(math.radians(30)), R3, 1e-9)
ck("Q12b", math.sin(math.radians(60)), R3, 1e-9)
# Q13 in a right triangle, sin A = opposite/hypotenuse (A) -> A
ck("Q13", True, True)
# Q14 cos 30 = √3/2 (A 1/2 B √2/2 C √3/2 D 1) -> C
ck("Q14", math.cos(math.radians(30)), R3, 1e-9)
# Q15 solutions of cos x = 1/2 in 0<=x<=360: 60, 300 (A 60,300 B 60,120 C 30,330 D 60 only) -> A
ck("Q15a", math.cos(math.radians(60)), 0.5, 1e-9)
ck("Q15b", math.cos(math.radians(300)), 0.5, 1e-9)

# ---------- theory questions ----------
# T1 convert 150 deg to radians = 5pi/6
ck("T1", math.radians(150), 5*math.pi/6, 1e-9)
# T2 solve sin x = cos x in 0<=x<=360: x=45, 225
ck("T2a", math.sin(math.radians(45)), math.cos(math.radians(45)), 1e-9)
ck("T2b", math.sin(math.radians(225)), math.cos(math.radians(225)), 1e-9)
# T3 prove (1 - sin^2 A)/cos A = cos A: 1-sin^2 = cos^2; cos^2/cos = cos ✓
ck("T3", (1 - math.sin(math.radians(40))**2) / math.cos(math.radians(40)), math.cos(math.radians(40)), 1e-9)
# T4 law of cosines: a=7,b=5,C=120 deg: c^2 = 49+25-2*35*cos120 = 74 - 70*(-0.5) = 74+35 = 109 -> c=√109≈10.4403
ck("T4", math.sqrt(109), 10.44030650891055, 1e-9)
# T5 area = 1/2 ab sinC: a=10,b=8,C=30 -> 0.5*80*0.5 = 20
ck("T5", 0.5*10*8*math.sin(math.radians(30)), 20.0, 1e-9)
# T6 solve 2cos x - 1 = 0 in 0<=x<=360: cos x = 1/2 -> 60, 300
ck("T6a", 2*0.5 - 1, 0.0, 1e-9)
ck("T6b", math.cos(math.radians(60)), 0.5, 1e-9)
ck("T6c", math.cos(math.radians(300)), 0.5, 1e-9)
# T7 height: angle of elevation 30, distance 50: h = 50 tan30 = 50/√3 ≈ 28.8675
ck("T7", 50 * math.tan(math.radians(30)), 28.867513459481287, 1e-9)
# T8 sin(x+30) = sin x cos30 + cos x sin30 at x=60: check compound formula
lhs = math.sin(math.radians(90))
rhs = math.sin(math.radians(60))*math.cos(math.radians(30)) + math.cos(math.radians(60))*math.sin(math.radians(30))
ck("T8 lhs", lhs, 1.0, 1e-9)
ck("T8 rhs", rhs, 1.0, 1e-9)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")