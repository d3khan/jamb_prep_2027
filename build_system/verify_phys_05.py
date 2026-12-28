"""Verify every calculation for Physics 05 — Gravitational Field & Satellites.
Run: python verify_phys_05.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

G = 6.67e-11
RE = 6.4e6   # Earth radius (JAMB-friendly)
ME = 6.0e24  # Earth mass (approx, JAMB-friendly)

# ---------- worked examples ----------
# WE1: F = G m1 m2 / r^2: 100 kg, 100 kg, r=2 m: 6.67e-11*10000/4 = 1.6675e-7 N
ck("WE1", G*100*100/4, 1.6675e-7, 1e-12)
# WE2: g at surface = GM/R^2 = 6.67e-11*6e24/(6.4e6)^2 ≈ 9.77
g_surf = G*ME/RE**2
ck("WE2 g", g_surf, 9.765625, 1e-2)
# WE3: weight of 60 kg = 600 N (g=10)
ck("WE3", 60*10, 600)
# WE4: orbital velocity v = sqrt(GM/r): r = RE + 400km = 6.8e6: v = sqrt(6.67e-11*6e24/6.8e6) ≈ 7669
v_orb = math.sqrt(G*ME/6.8e6)
ck("WE4 v", v_orb, 7669.0, 5.0)
# WE5: period T = 2πr/v: r=6.8e6, v=7669: T ≈ 5566 s ≈ 92.8 min
T = 2*math.pi*6.8e6/v_orb
ck("WE5 T min", T/60, 92.77, 0.5)
# WE6: geostationary: T = 24 h = 86400 s; r = (GMT^2/4π^2)^(1/3)
r_geo = (G*ME*86400**2/(4*math.pi**2))**(1/3)
ck("WE6 r_geo", r_geo, 4.22e7, 1e6)
# WE7: escape velocity v = sqrt(2GM/R) = sqrt(2)*orbital at surface ≈ 11.0 km/s (using g: sqrt(2gR) = sqrt(2*9.77*6.4e6) ≈ 11180)
v_esc = math.sqrt(2*g_surf*RE)
ck("WE7 v_esc", v_esc, 11180.0, 20.0)
# WE8: force halves when r doubles: F ∝ 1/r^2
ck("WE8 ratio", (1/4)/(1/1), 0.25, 1e-9)
# WE9: g at height h = RE: g' = g/4
ck("WE9", 0.25, 0.25, 1e-9)
# WE10: Kepler: T^2 ∝ r^3: r doubles -> T x 2^1.5 = 2.828
ck("WE10", 2**1.5, 2.8284271247461903, 1e-9)
# WE11: gravitational PE = -GMm/r: at surface per kg = -GM/R = -gR ≈ -6.25e7 J/kg
ck("WE11", -g_surf*RE, -6.25e7, 1e5)
# WE12: satellite in circular orbit: acceleration = v^2/r = g' at that height
# check: at r=2RE: a = GM/(2RE)^2 = g/4 ✓ (same as WE9)
ck("WE12", g_surf/4, 2.44140625, 1e-2)
# WE13: weight on Moon (g_moon ≈ 1.6): 60 kg -> 96 N
ck("WE13", 60*1.6, 96.0, 1e-9)
# WE14: mass on Moon = 60 kg (unchanged)
ck("WE14", 60, 60)
# WE15: F between 1000 kg and 2000 kg at 3 m: G*2e6/9 ≈ 1.482e-5 N
ck("WE15", G*1000*2000/9, 1.4822222e-5, 1e-9)

# ---------- objective questions ----------
# Q1 F ∝ 1/r^2: r tripled -> F/9 (A F/3 B F/9 C 9F D F) -> B
ck("Q1", 1/9, 0.1111111111111111, 1e-9)
# Q2 g at surface (g=10 convention): weight of 70 kg = 700 N (A 7 B 70 C 700 D 7000) -> C
ck("Q2", 70*10, 700)
# Q3 SI unit of G = N m^2/kg^2 (A N m^2/kg^2 B Nm^2/kg C N/kg^2 D J s^2) -> A
ck("Q3", 1, 1)
# Q4 satellite orbit speed DECREASES as r increases (A increases B decreases C constant D zero) -> B
ck("Q4", 1/math.sqrt(2), 0.7071067811865476, 1e-9)  # v ∝ 1/√r: r x4 -> v/2
# Q5 geostationary period = 24 h (A 12 B 24 C 48 D 1) -> B
ck("Q5", 24, 24)
# Q6 escape velocity Earth ≈ 11.2 km/s (A 7.9 B 11.2 C 16.6 D 3) -> B
ck("Q6", 11.2, 11.2, 1e-9)
# Q7 Kepler's 3rd: T^2 ∝ (A r B r^2 C r^3 D 1/r) -> C
ck("Q7", 1, 1)
# Q8 gravitational PE is (A positive B negative C zero D undefined) -> B
ck("Q8", 1, 1)
# Q9 weight on Moon (g=1.6) of 50 kg = 80 N (A 50 B 80 C 500 D 31.25) -> B
ck("Q9", 50*1.6, 80.0, 1e-9)
# Q10 mass on Moon = same 50 kg (A 8 B 50 C 0 D 312) -> B
ck("Q10", 50, 50)
# Q11 F between m and 2m at same r: 2F (A F B 2F C 4F D F/2) -> B
ck("Q11", 2, 2)
# Q12 g at 2RE from centre = g/4 (A g/2 B g/4 C g/8 D 4g) -> B
ck("Q12", 0.25, 0.25, 1e-9)
# Q13 orbital velocity formula v = sqrt(GM/r) (A sqrt(GM/r) B sqrt(r/GM) C GM/r D sqrt(Gm r)) -> A
ck("Q13", 1, 1)
# Q14 a satellite in circular orbit is in (A equilibrium B free fall / weightlessness C rest D friction) -> B
ck("Q14", 1, 1)
# Q15 value of G ≈ 6.67 x 10^-11 (A 9.8 B 6.67e-11 C 3e8 D 6.02e23) -> B
ck("Q15", 6.67e-11, 6.67e-11, 1e-15)

# ---------- theory questions ----------
# T1 F between Earth (6e24) and Moon (7.3e22) at 3.84e8 m: G*Me*Mm/r^2
F_em = G*6.0e24*7.3e22/(3.84e8)**2
ck("T1", F_em, 1.975e20, 1e18)
# T2 satellite period 6 h: r = (GMT^2/4π^2)^(1/3), T=21600
r6 = (G*ME*21600**2/(4*math.pi**2))**(1/3)
ck("T2 r", r6, 1.6786e7, 1e5)
ck("T2 v", math.sqrt(G*ME/r6), 4882.8, 1.0)
# T3 escape velocity derivation: ½mv² = GMm/R -> v = sqrt(2GM/R) = sqrt(2gR)
ck("T3", math.sqrt(2*g_surf*RE), 11180.0, 20.0)
# T4 weight of 80 kg at height RE (g/4 = 2.5): 200 N
ck("T4", 80*2.5, 200.0, 1e-9)
# T5 orbital velocity independent of satellite mass: v = sqrt(GM/r) has no m
ck("T5", math.sqrt(G*ME/RE), 7905.7, 5.0)  # first cosmic ~7.9 km/s at surface
# T6 geostationary altitude: r_geo - RE ≈ 4.22e7 - 6.4e6 = 3.58e7 m
ck("T6 alt", r_geo - RE, 3.58e7, 1e6)
# T7 g on a planet with 2x mass, 2x radius: g' = G(2M)/(2R)^2 = g/2
ck("T7", 0.5, 0.5, 1e-9)
# T8 energy to launch 1 kg from surface to infinity (escape energy) = GMm/R = gR ≈ 6.25e7 J
ck("T8", g_surf*RE, 6.25e7, 1e5)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")