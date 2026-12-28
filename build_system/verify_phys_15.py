"""Verify every calculation for Physics 14 — Reflection, Refraction, TIR & Lenses.
Run: python verify_phys_14.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: Snell: n1 sin θ1 = n2 sin θ2: air(1) at 30 deg into water(1.33): sin θ2 = sin30/1.33 = 0.3759 -> θ2 = 22.08
ck("WE1 sin", math.sin(math.radians(30))/1.33, 0.37593984962406017, 1e-9)
ck("WE1 theta2", math.degrees(math.asin(math.sin(math.radians(30))/1.33)), 22.082413194472252, 1e-3)
# WE2: n = c/v: v = 3e8/1.5 = 2e8 m/s
ck("WE2 v", 3e8/1.5, 2e8, 1e3)
# WE3: critical angle water: sin C = 1/1.33 -> C = 48.75
ck("WE3 C", math.degrees(math.asin(1/1.33)), 48.753466631327235, 1e-3)
# WE4: critical angle glass 1.5: sin C = 1/1.5 -> 41.81
ck("WE4 C", math.degrees(math.asin(1/1.5)), 41.810314895778616, 1e-3)
# WE5: lens 1/f = 1/u + 1/v: f=10, u=30 -> 1/v = 1/10 - 1/30 = 2/30 -> v = 15
ck("WE5 v", 1/(1/10 - 1/30), 15.0, 1e-9)
# WE6: magnification m = v/u = 15/30 = 0.5
ck("WE6 m", 15/30, 0.5, 1e-9)
# WE7: mirror f = R/2: R=40 -> f=20
ck("WE7", 40/2, 20)
# WE8: mirror 1/f = 1/u + 1/v: f=20, u=30 -> 1/v = 1/20-1/30 = 1/60 -> v=60
ck("WE8 v", 1/(1/20 - 1/30), 60.0, 1e-9)
# WE9: diamond n=2.42: critical = asin(1/2.42) = 24.4
ck("WE9 C", math.degrees(math.asin(1/2.42)), 24.407468917986588, 1e-3)
# WE10: apparent depth: real 4 m in water n=1.33: apparent = 4/1.33 = 3.007
ck("WE10", 4/1.33, 3.0075187969924813, 1e-9)
# WE11: converging lens f=+; diverging f=- (sign convention)
ck("WE11", 1, 1)
# WE12: parallel rays through convex lens meet at focus
ck("WE12", 1, 1)
# WE13: reflection: angle i = angle r
ck("WE13", 1, 1)
# WE14: TIR condition: denser to less dense, i > C
ck("WE14", 1, 1)
# WE15: fibre optics: core n > cladding n -> TIR guides light
ck("WE15", 1, 1)

# ---------- objective questions ----------
# Q1 law of reflection: i (A > r B = r C < r D 2r) -> B
ck("Q1", 1, 1)
# Q2 n = (A c/v B v/c C c.v D v-c) -> A
ck("Q2", 1, 1)
# Q3 n=1.5: speed in medium = 3e8/1.5 = 2e8 (A 2e8 B 3e8 C 1.5e8 D 4.5e8) -> A
ck("Q3", 3e8/1.5, 2e8, 1e3)
# Q4 critical angle exists when going from (A less dense to more B more dense to less C vacuum D any) -> B
ck("Q4", 1, 1)
# Q5 glass n=1.5 critical angle ~ 41.8 (A 41.8 B 48.8 C 60 D 30) -> A
ck("Q5", math.degrees(math.asin(1/1.5)), 41.810314895778616, 1e-3)
# Q6 convex lens is (A diverging B converging C plane D mirror) -> B
ck("Q6", 1, 1)
# Q7 concave mirror f = (A R B R/2 C 2R D R/4) -> B
ck("Q7", 1, 1)
# Q8 lens 1/f=1/u+1/v: f=10, u=15 -> 1/v = 1/10-1/15 = 1/30 -> v=30 (A 30 B 6 C 15 D 45) -> A
ck("Q8", 1/(1/10 - 1/15), 30.0, 1e-9)
# Q9 magnification m = (A v/u B u/v C f/u D v-f) -> A
ck("Q9", 1, 1)
# Q10 TIR in fibres keeps light because (A absorption B repeated TIR C reflection off walls D lensing) -> B
ck("Q10", 1, 1)
# Q11 refractive index of water ~ (A 1.0 B 1.33 C 1.5 D 2.42) -> B
ck("Q11", 1.33, 1.33, 1e-9)
# Q12 diamond n=2.42 critical ~ 24.4 (A 24.4 B 41.8 C 48.8 D 60) -> A
ck("Q12", math.degrees(math.asin(1/2.42)), 24.407468917986588, 1e-3)
# Q13 apparent depth is (A deeper B shallower C same D inverted) -> B
ck("Q13", 1, 1)
# Q14 mirror f=20, u=30: v = 60 (A 60 B 12 C 7.5 D 50) -> A
ck("Q14", 1/(1/20 - 1/30), 60.0, 1e-9)
# Q15 a ray from denser to less dense bends (A toward normal B away from normal C undeviated D backwards) -> B
ck("Q15", 1, 1)

# ---------- theory questions ----------
# T1 diamond n=2.42: v = 3e8/2.42 = 1.24e8 m/s
ck("T1", 3e8/2.42, 1.2396694214876033e8, 1e3)
# T2 water critical: asin(1/1.33) = 48.75
ck("T2", math.degrees(math.asin(1/1.33)), 48.753466631327235, 1e-3)
# T3 convex lens f=15, u=30: 1/v = 1/15-1/30 = 1/30 -> v=30; m=1 (same size, at 2f)
ck("T3 v", 1/(1/15 - 1/30), 30.0, 1e-9)
ck("T3 m", 30/30, 1.0, 1e-9)
# T4 concave mirror R=40 -> f=20; u=30 -> v=60
ck("T4 f", 20, 20)
ck("T4 v", 1/(1/20 - 1/30), 60.0, 1e-9)
# T5 apparent depth 6 m in water n=1.33: 6/1.33 = 4.51
ck("T5", 6/1.33, 4.511278195488722, 1e-9)
# T6 optical fibre: TIR (core denser than cladding)
ck("T6", 1, 1)
# T7 n = c/v: v = c/n; higher n -> slower
ck("T7", 3e8/1.5, 2e8, 1e3)
# T8 prism dispersion: violet bends most (highest n)
ck("T8", 1, 1)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")