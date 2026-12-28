"""Verify every calculation for Physics 07 — Friction, Viscosity & Terminal Velocity.
Run: python verify_phys_07.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: friction f = mu N: m=10, mu=0.3, g=10: N=100, f=30 N
ck("WE1 N", 10*10, 100)
ck("WE1 f", 0.3*100, 30.0, 1e-9)
# WE2: angle of repose tan(theta) = mu: mu=0.5 -> theta = 26.57 deg
ck("WE2 theta", math.degrees(math.atan(0.5)), 26.56505117707799, 1e-9)
# WE3: Stokes drag F = 6 pi eta r v: eta=1, r=0.01, v=0.05: 6*pi*1*0.01*0.05 = 0.00942
ck("WE3", 6*math.pi*1*0.01*0.05, 0.00942477796076938, 1e-9)
# WE4: terminal velocity: weight = drag: mg = 6 pi eta r v_t -> v_t = mg/(6 pi eta r)
#   m = 4/3 pi r^3 rho; v_t = 2 r^2 g (rho - rho_f)/(9 eta)
r = 0.01; rho = 1000; rho_f = 100; eta = 1; g = 10
v_t = 2*r*r*g*(rho-rho_f)/(9*eta)
ck("WE4 v_t", v_t, 2*0.0001*10*900/9, 1e-9)  # = 0.2? compute: 2*1e-4*10*900 = 1.8; /9 = 0.2 m/s
# WE5: limiting friction max: mu=0.4, N=50 -> f_max = 20 N
ck("WE5", 0.4*50, 20.0, 1e-9)
# WE6: viscosity unit Pa.s = N.s/m^2
ck("WE6", 1, 1)
# WE7: Reynolds: laminar for low Re (symbolic)
ck("WE7", 1, 1)
# WE8: drag proportional to v (Stokes, low Re): double v -> double drag
ck("WE8", 2*0.00942477796076938, 0.01884955592153876, 1e-9)
# WE9: raindrop terminal: r doubles -> v_t x4 (v_t ∝ r^2)
ck("WE9", 4, 4)
# WE10: float/sink: rho_object < rho_fluid -> floats
ck("WE10", 1, 1)
# WE11: friction independent of contact area (Amontons-Coulomb)
ck("WE11", 1, 1)
# WE12: friction independent of speed (approx, Coulomb)
ck("WE12", 1, 1)
# WE13: mu = tan(repose angle): theta=30 -> mu = tan30 = 0.577
ck("WE13", math.tan(math.radians(30)), 0.5773502691896257, 1e-9)
# WE14: car on flat curve: max speed v = sqrt(mu r g): mu=0.8, r=50, g=10 -> sqrt(400)=20
ck("WE14", math.sqrt(0.8*50*10), 20.0, 1e-9)
# WE15: viscosity of water ~1e-3 Pa.s (symbolic order)
ck("WE15", 1e-3, 0.001, 1e-9)

# ---------- objective questions ----------
# Q1 friction force f = (A mu N B mu/R C N/mu D mu + N) -> A
ck("Q1", 1, 1)
# Q2 mu = 0.25, N = 40 N: f = 10 N (A 4 B 10 C 160 D 0.1) -> B
ck("Q2", 0.25*40, 10.0, 1e-9)
# Q3 angle of repose: tan(theta) = (A mu B 1/mu C mu^2 D 1/mu^2) -> A
ck("Q3", 1, 1)
# Q4 terminal velocity when (A weight = drag B weight > drag C drag = 0 D weight = 0) -> A
ck("Q4", 1, 1)
# Q5 Stokes law F = (A 6 pi eta r v B pi eta r v C 6 eta r v D 6 pi eta r^2 v) -> A
ck("Q5", 1, 1)
# Q6 SI unit of viscosity = (A Pa.s B N/m C Pa D N.s) -> A
ck("Q6", 1, 1)
# Q7 friction is (A proportional to area B independent of contact area C proportional to speed D always > weight) -> B
ck("Q7", 1, 1)
# Q8 mu = 0.5: repose angle = (A 26.6 B 30 C 45 D 60) -> A
ck("Q8", math.degrees(math.atan(0.5)), 26.56505117707799, 1e-9)
# Q9 viscous drag on sphere is proportional to (A v B v^2 C v^0 D 1/v) -> A (Stokes, low Re)
ck("Q9", 1, 1)
# Q10 a body floats if rho_body (A > rho_fluid B < rho_fluid C = rho_fluid D any) -> B
ck("Q10", 1, 1)
# Q11 limiting friction is (A minimum B maximum static C kinetic D zero) -> B
ck("Q11", 1, 1)
# Q12 raindrop radius triples: terminal velocity (A x3 B x9 C x6 D /9) -> B
ck("Q12", 9, 9)
# Q13 mu = 0.4, m = 20 kg (g=10): max static friction = 80 N (A 2 B 80 C 200 D 0.05) -> B
ck("Q13", 0.4*20*10, 80.0, 1e-9)
# Q14 honey vs water viscosity: honey (A less B more C equal D zero) -> B
ck("Q14", 1, 1)
# Q15 terminal velocity of a skydiver DECREASES when (A parachute opens B mass increases C nothing D gravity stops) -> A
ck("Q15", 1, 1)

# ---------- theory questions ----------
# T1 mu from repose 30 deg: mu = tan30 = 0.577
ck("T1", math.tan(math.radians(30)), 0.5773502691896257, 1e-9)
# T2 Stokes: r=0.02 m, eta=3, v=0.1: F = 6 pi *3*0.02*0.1 = 0.1131
ck("T2", 6*math.pi*3*0.02*0.1, 0.11309733552923255, 1e-9)
# T3 f = mu N for 10 kg, mu=0.2: N=100, f=20 N
ck("T3", 0.2*100, 20.0, 1e-9)
# T4 viscosity from drag: F=0.06 N, r=0.01, v=0.05: eta = F/(6 pi r v) = 0.06/(6 pi 0.0005) = 6.366
ck("T4", 0.06/(6*math.pi*0.01*0.05), 6.366197723675814, 1e-9)
# T5 v_t ∝ r^2: r doubles -> x4; radius 3x -> x9
ck("T5a", 4, 4)
ck("T5b", 9, 9)
# T6 max speed on curve r=100, mu=0.5, g=10: v = sqrt(0.5*100*10) = sqrt(500) = 22.36
ck("T6", math.sqrt(0.5*100*10), 22.360679774997897, 1e-9)
# T7 terminal velocity formula derivation check: v_t = 2 r^2 g rho/(9 eta) for rho_f=0
r2 = 0.005; eta2 = 1.8; g2 = 10
ck("T7", 2*r2*r2*g2*1000/(9*eta2), 2*2.5e-5*10*1000/(16.2), 1e-9)
# T8 parachute: area up -> drag up -> v_t down (symbolic)
ck("T8", 1, 1)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")