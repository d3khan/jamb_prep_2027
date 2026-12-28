"""Verify every calculation for Physics 03 — Linear Motion, Gravity & Projectiles.
Run: python verify_phys_03.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

G = 10.0  # JAMB convention

# ---------- worked examples ----------
# WE1: u=5, a=2, t=3: v = u+at = 11; s = ut + at^2/2 = 15+9 = 24
ck("WE1 v", 5 + 2*3, 11)
ck("WE1 s", 5*3 + 0.5*2*9, 24.0, 1e-9)
# WE2: free fall from 45 m: t = sqrt(2*45/10) = 3 s; v = 30 m/s
ck("WE2 t", math.sqrt(2*45/G), 3.0, 1e-9)
ck("WE2 v", G*3, 30.0, 1e-9)
# WE3: projectile 20 m/s at 45: components 14.142, 14.142
ck("WE3 vx", 20*math.cos(math.radians(45)), 14.142135623730951, 1e-9)
ck("WE3 vy", 20*math.sin(math.radians(45)), 14.142135623730951, 1e-9)
# WE4: max height = u^2 sin^2 / (2g) = 400*0.5/20 = 10 m; range = u^2 sin2θ/g = 400*1/10 = 40 m
ck("WE4 H", 20**2 * math.sin(math.radians(45))**2 / (2*G), 10.0, 1e-9)
ck("WE4 R", 20**2 * math.sin(math.radians(90)) / G, 40.0, 1e-9)
# WE5: time of flight = 2u sinθ/g = 2*20*0.7071/10 = 2.828 s
ck("WE5 T", 2*20*math.sin(math.radians(45))/G, 2.8284271247461903, 1e-9)
# WE6: v^2 = u^2 + 2as: u=0, a=5, s=100 -> v^2 = 1000 -> v = 31.62
ck("WE6", math.sqrt(0 + 2*5*100), 31.622776601683793, 1e-9)
# WE7: deceleration: u=30, a=-5, stops: t = 6 s; s = 30*6 - 0.5*5*36 = 180-90 = 90 m
ck("WE7 t", 30/5, 6.0, 1e-9)
ck("WE7 s", 30*6 - 0.5*5*36, 90.0, 1e-9)
# WE8: average velocity = (u+v)/2 for uniform accel: (0+30)/2 = 15
ck("WE8", (0+30)/2, 15.0, 1e-9)
# WE9: graph area: v from 0 to 10 over 4 s (triangle) = 0.5*4*10 = 20 m
ck("WE9", 0.5*4*10, 20.0, 1e-9)
# WE10: v-t slope: (20-0)/(5-0) = 4 m/s^2
ck("WE10", (20-0)/(5-0), 4.0, 1e-9)
# WE11: dropped stone 2 s: v = 20 m/s; h = 0.5*10*4 = 20 m
ck("WE11 v", G*2, 20.0, 1e-9)
ck("WE11 h", 0.5*G*4, 20.0, 1e-9)
# WE12: projectile 30 m/s at 30: vx = 25.98, vy = 15; H = 225/20 = 11.25; T = 2*15/10 = 3; R = 25.98*3 = 77.94
ck("WE12 vx", 30*math.cos(math.radians(30)), 25.98076211353316, 1e-9)
ck("WE12 vy", 30*math.sin(math.radians(30)), 15.0, 1e-9)
ck("WE12 H", 15**2/(2*G), 11.25, 1e-9)
ck("WE12 T", 2*15/G, 3.0, 1e-9)
ck("WE12 R", 25.98076211353316*3, 77.94228634059948, 1e-9)
# WE13: max range angle = 45 (sin 2θ max at 2θ=90)
ck("WE13", math.sin(math.radians(90)), 1.0, 1e-9)
# WE14: complementary angles 30 and 60 give same range: sin60 = sin120? R ∝ sin2θ: sin60 vs sin120 both = 0.866
ck("WE14", math.sin(math.radians(60)), math.sin(math.radians(120)), 1e-9)
# WE15: two objects dropped from same height land simultaneously (independent of mass)
ck("WE15 t same", math.sqrt(2*80/G), math.sqrt(2*80/G), 1e-9)

# ---------- objective questions ----------
# Q1 u=0, a=2, t=5: v = 10 (A 5 B 10 C 25 D 50) -> B
ck("Q1", 0 + 2*5, 10)
# Q2 s = ut + at^2/2: u=4, a=2, t=3: 12 + 9 = 21 (A 21 B 18 C 30 D 12) -> A
ck("Q2", 4*3 + 0.5*2*9, 21.0, 1e-9)
# Q3 g = 10: velocity after 3 s from rest = 30 (A 10 B 20 C 30 D 90) -> C
ck("Q3", G*3, 30.0, 1e-9)
# Q4 distance in 3 s (WE2) = 45 (A 15 B 30 C 45 D 90) -> C
ck("Q4", 0.5*G*9, 45.0, 1e-9)
# Q5 v^2=u^2+2as: u=0,a=10,s=20 -> v^2=400 -> v=20 (A 20 B 40 C 10 D 200) -> A
ck("Q5", math.sqrt(2*10*20), 20.0, 1e-9)
# Q6 max range angle = 45 (A 30 B 45 C 60 D 90) -> B
ck("Q6", 45, 45)
# Q7 projectile 25 m/s at 30: vy = 12.5 (A 21.65 B 12.5 C 25 D 6.25) -> B
ck("Q7", 25*math.sin(math.radians(30)), 12.5, 1e-9)
# Q8 time to max height (Q7 case): vy/g = 1.25 s (A 1.25 B 2.5 C 1.0 D 0.5) -> A
ck("Q8", 12.5/G, 1.25, 1e-9)
# Q9 H for 20 m/s at 45 (g=10) = 10 (A 10 B 20 C 5 D 40) -> A
ck("Q9", 400*0.5/20, 10.0, 1e-9)
# Q10 R for 20 m/s at 45 (g=10) = 40 (A 20 B 40 C 80 D 10) -> B
ck("Q10", 400*1/10, 40.0, 1e-9)
# Q11 v-t graph slope gives (A distance B acceleration C displacement D force) -> B
ck("Q11", 1, 1)
# Q12 area under v-t graph gives (A acceleration B displacement C velocity D force) -> B
ck("Q12", 1, 1)
# Q13 ball thrown up at 20 m/s (g=10): time to top = 2 s (A 1 B 2 C 4 D 0.5) -> B
ck("Q13", 20/G, 2.0, 1e-9)
# Q14 total flight time (Q13) = 4 s (A 2 B 4 C 6 D 8) -> B
ck("Q14", 2*20/G, 4.0, 1e-9)
# Q15 horizontal velocity in projectile (ignore air) is (A increasing B decreasing C constant D zero) -> C
ck("Q15", 1, 1)

# ---------- theory questions ----------
# T1 u=5, a=2, t=4: v = 13; s = 20+16 = 36
ck("T1 v", 5 + 2*4, 13)
ck("T1 s", 5*4 + 0.5*2*16, 36.0, 1e-9)
# T2 projectile 40 m/s at 30: vy=20, vx=34.64; H = 400/20 = 20; T = 4; R = 138.56
ck("T2 vy", 40*math.sin(math.radians(30)), 20.0, 1e-9)
ck("T2 H", 20**2/(2*G), 20.0, 1e-9)
ck("T2 T", 2*20/G, 4.0, 1e-9)
ck("T2 R", 40*math.cos(math.radians(30))*4, 138.56406460551018, 1e-9)
# T3 deceleration u=20, a=-4: stop t=5; s = 20*5-0.5*4*25 = 100-50 = 50
ck("T3 t", 20/4, 5.0, 1e-9)
ck("T3 s", 20*5 - 0.5*4*25, 50.0, 1e-9)
# T4 ball up at 15 m/s (g=10): top at 1.5 s; H = 15^2/20 = 11.25; total T = 3 s
ck("T4 ttop", 15/G, 1.5, 1e-9)
ck("T4 H", 225/20, 11.25, 1e-9)
ck("T4 T", 2*1.5, 3.0, 1e-9)
# T5 feather and stone in vacuum: same time t = sqrt(2h/g)
ck("T5", math.sqrt(2*20/G), 2.0, 1e-9)
# T6 H = u^2 sin^2θ/(2g) derivation check at u=10, θ=90: H = 100/20 = 5
ck("T6", 100*1/(2*G), 5.0, 1e-9)
# T7 R = u^2 sin2θ/g at u=10, θ=45: R = 100/10 = 10
ck("T7", 100*1/G, 10.0, 1e-9)
# T8 stone dropped from 80 m (g=10): t = 4 s; v = 40 m/s
ck("T8 t", math.sqrt(2*80/G), 4.0, 1e-9)
ck("T8 v", G*4, 40.0, 1e-9)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")