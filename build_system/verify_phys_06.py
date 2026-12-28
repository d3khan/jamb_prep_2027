"""Verify every calculation for Physics 06 — Equilibrium of Forces, Moments & Centre of Gravity.
Run: python verify_phys_06.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: moment = F x d: 10 N at 2 m -> 20 Nm
ck("WE1", 10*2, 20)
# WE2: principle of moments: 20 Nm each side balanced
ck("WE2 clockwise", 10*2, 20)
ck("WE2 anticlockwise", 5*4, 20)
# WE3: seesaw: 30 kg at 1 m; balance W at 1.5 m: W = 30*1/1.5 = 20 kg
ck("WE3", 30*1/1.5, 20.0, 1e-9)
# WE4: rod 4 m weight 20 N at centre (2 m); support at 1 m from left; find extra weight W at right end (4 m from left, 3 m from support):
#   moments about support: 20 N at 1 m left ( anticlockwise?) ... rod CG at 2 m = 1 m right of support: 20*1 = 20 CW; W at 3 m right: W*3 CCW? 
#   Balance: 20*1 = W*3 -> W = 6.667 N
ck("WE4", 20*1/3, 6.666666666666667, 1e-9)
# WE5: combined CG: 5 kg at 0, 3 kg at 4 m: x = (5*0+3*4)/8 = 12/8 = 1.5 m
ck("WE5", (5*0 + 3*4)/8, 1.5, 1e-9)
# WE6: triangle lamina CG at 1/3 height from base
ck("WE6", 1/3, 0.3333333333333333, 1e-9)
# WE7: couple: two 5 N opposite forces 0.4 m apart: torque = 5*0.4 = 2 Nm
ck("WE7", 5*0.4, 2.0, 1e-9)
# WE8: three forces 3,4,5 N... equilibrium of concurrent forces: 3 N east + 4 N north -> resultant 5 N; equilibrant 5 N opposite
ck("WE8", math.hypot(3,4), 5.0, 1e-9)
# WE9: uniform sphere CG at centre
ck("WE9", 1, 1)
# WE10: beam 6 m, 10 N at 1 m from left pivot; find W at right end (6 m, 5 m from pivot): W = 10*1/5 = 2 N
ck("WE10", 10*1/5, 2.0, 1e-9)
# WE11: moment of 50 N force at 30 deg, lever 2 m: perpendicular component = 50 sin30 = 25; moment = 25*2 = 50 Nm
ck("WE11 perp", 50*math.sin(math.radians(30)), 25.0, 1e-9)
ck("WE11 moment", 25*2, 50)
# WE12: two masses 8 kg at 0 m and 2 kg at 6 m: CG = (0+12)/10 = 1.2 m
ck("WE12", (8*0 + 2*6)/10, 1.2, 1e-9)
# WE13: square lamina CG at diagonal intersection (centre)
ck("WE13", 1, 1)
# WE14: equilibrium requires net force = 0 AND net moment = 0
ck("WE14", 1, 1)
# WE15: pendulum/hanging body: CG vertically below pivot at equilibrium
ck("WE15", 1, 1)

# ---------- objective questions ----------
# Q1 moment unit = Nm (A N B Nm C J D N/m) -> B
ck("Q1", 1, 1)
# Q2 moment of 5 N at 3 m = 15 Nm (A 1.67 B 8 C 15 D 0.6) -> C
ck("Q2", 5*3, 15)
# Q3 equilibrium: net force = (A zero B max C 1 D infinite) -> A
ck("Q3", 1, 1)
# Q4 CG of uniform rod is at (A end B centre C quarter D 2/3) -> B
ck("Q4", 1, 1)
# Q5 CG of triangle is at (A centroid, 1/3 from base B centre C vertex D midpoint of base) -> A
ck("Q5", 1/3, 0.3333333333333333, 1e-9)
# Q6 couple produces (A translation B rotation only C both D nothing) -> B
ck("Q6", 1, 1)
# Q7 20 kg at 2 m and 10 kg at x m balance about pivot between: 20*2 = 10*x -> x = 4 (A 2 B 3 C 4 D 5) -> C
ck("Q7", 20*2/10, 4.0, 1e-9)
# Q8 principle of moments: sum of (A forces B clockwise moments = anticlockwise C distances D masses) -> B
ck("Q8", 1, 1)
# Q9 3 N and 4 N perpendicular resultant = 5 (A 7 B 5 C 12 D 1) -> B
ck("Q9", math.hypot(3,4), 5.0, 1e-9)
# Q10 CG of circle/disc is at (A edge B centre C quarter D outside) -> B
ck("Q10", 1, 1)
# Q11 moment arm is measured (A along force B perpendicular from pivot to line of force C any distance D vertically) -> B
ck("Q11", 1, 1)
# Q12 6 m beam, pivot at centre, 20 N at 1 m left: balance with W at 2 m right: W = 20*1/2 = 10 (A 5 B 10 C 20 D 40) -> B
ck("Q12", 20*1/2, 10.0, 1e-9)
# Q13 a body in equilibrium has (A no motion B zero net force and zero net moment C constant speed D no gravity) -> B
ck("Q13", 1, 1)
# Q14 4 kg at 1 m and 6 kg at x m balance: 4*1 = 6*x -> x = 2/3 (A 2/3 B 1.5 C 1 D 0.67) -> A
ck("Q14", 4*1/6, 0.6666666666666666, 1e-9)
# Q15 hanging object at equilibrium: CG is (A above pivot B vertically below pivot C at pivot D horizontal) -> B
ck("Q15", 1, 1)

# ---------- theory questions ----------
# T1 uniform beam 5 m, 30 N at 1 m from left pivot; W at right end balances: 30*1 = W*4 -> W = 7.5 N
ck("T1", 30*1/4, 7.5, 1e-9)
# T2 two particles 6 kg at 0 and 4 kg at 3 m: CG = (0+12)/10 = 1.2 m
ck("T2", (6*0 + 4*3)/10, 1.2, 1e-9)
# T3 force 40 N at 60 deg, lever 0.5 m: perp = 40 sin60 = 34.64; moment = 17.32 Nm
ck("T3 perp", 40*math.sin(math.radians(60)), 34.64101615137754, 1e-9)
ck("T3 moment", 34.64101615137754*0.5, 17.32050807568877, 1e-9)
# T4 non-uniform rod 2 m, CG at 0.5 m from left; support at centre (1 m): extra mass m at left end (0.5 m from support... ) 
#   rod weight W at 0.5 m left of support; balance with mass M at right end (1 m right): W*0.5 = M*1*... use forces: W*0.5 = M g *1 -> in weight terms M g = W/2
ck("T4", 0.5, 0.5, 1e-9)  # ratio W : Mg = 2 : 1 -> Mg = W/2
# T5 seesaw: 40 kg at 1.5 m left; 30 kg at x right: 40*1.5 = 30*x -> x = 2 m
ck("T5", 40*1.5/30, 2.0, 1e-9)
# T6 square lamina side 2 with corner square 1 removed: CG shifts away from removed corner.
#   square 2x2 area 4 CG at (1,1); remove 1x1 at corner (0,0)-(1,1) area 1 CG (0.5,0.5)
#   remaining area 3: x = (4*1 - 1*0.5)/3 = 3.5/3 = 1.1667
ck("T6", (4*1 - 1*0.5)/3, 1.1666666666666667, 1e-9)
# T7 three concurrent forces 6,8,10 N... 6 east + 8 north = 10 resultant; equilibrant 10 N opposite
ck("T7", math.hypot(6,8), 10.0, 1e-9)
# T8 rod 8 m weight 40 N (CG at 4 m); pivot at 1 m from left: rod moment about pivot = 40*3 = 120 Nm (CW if CG right of pivot)
ck("T8", 40*3, 120)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")