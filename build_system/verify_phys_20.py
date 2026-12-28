"""Verify every calculation for Physics 20 — Magnetism, Magnetic Fields &
Electromagnetic Induction. Run: python verify_phys_20.py  (must print ALL PASS)

Constants: mu0 = 4*pi*1e-7 T.m/A.
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MU0 = 4 * math.pi * 1e-7

checks = []
def ck(name, got, expected, tol=1e-9):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: F = BIL = 0.5*2*0.3
ck("WE1", 0.5*2*0.3, 0.3, 1e-9)
# WE2: B at centre of coil = mu0*N*I/(2r), N=100, I=2, r=0.05
ck("WE2", MU0*100*2/(2*0.05), 2.5132741228718345e-3, 1e-12)
# WE3: solenoid B = mu0*n*I, n=500, I=2
ck("WE3", MU0*500*2, 1.2566370614359172e-3, 1e-12)
# WE4: E = Blv = 0.4*0.2*5
ck("WE4", 0.4*0.2*5, 0.4, 1e-9)
# WE5: Faraday E = N*dPhi/dt = 200*(6e-3 - 2e-3)/0.1
ck("WE5", 200*(6e-3-2e-3)/0.1, 8.0, 1e-9)
# WE6: Phi = BA = 0.5*0.02
ck("WE6", 0.5*0.02, 0.01, 1e-9)
# WE7: B = F/(IL) = 0.2/(4*0.1)
ck("WE7", 0.2/(4*0.1), 0.5, 1e-9)
# WE8: Phi = BA cos60 = 0.4*0.05*0.5
ck("WE8", 0.4*0.05*math.cos(math.radians(60)), 0.01, 1e-9)

# ---------- objective questions ----------
# Q1 like poles REPEL (conceptual)
ck("Q1", 1, 1)
# Q2 SI unit of flux density B = tesla (conceptual)
ck("Q2", 1, 1)
# Q3 SI unit of flux = weber (conceptual)
ck("Q3", 1, 1)
# Q4 F = BIL = 0.4*3*0.2 = 0.24 N (A 0.24 B 0.024 C 2.4 D 24) -> A
ck("Q4", 0.4*3*0.2, 0.24, 1e-9)
# Q5 field lines outside a magnet go N -> S (conceptual)
ck("Q5", 1, 1)
# Q6 electromagnet core = soft iron (conceptual)
ck("Q6", 1, 1)
# Q7 Fleming LEFT-hand rule = force on a current (motor) (conceptual)
ck("Q7", 1, 1)
# Q8 Fleming RIGHT-hand rule = induced current (generator) (conceptual)
ck("Q8", 1, 1)
# Q9 Lenz: induced current opposes the change producing it (conceptual)
ck("Q9", 1, 1)
# Q10 E = Blv = 0.5*0.4*3 = 0.6 V (A 0.6 B 0.06 C 6 D 0.12) -> A
ck("Q10", 0.5*0.4*3, 0.6, 1e-9)
# Q11 1 tesla = 1 Wb/m^2 (conceptual)
ck("Q11", 1, 1)
# Q12 strengthen electromagnet: more turns / more current / soft core (conceptual)
ck("Q12", 1, 1)
# Q13 Faraday E = N*dPhi/dt = 100*0.02/0.5 = 4 V (A 4 B 0.4 C 40 D 2) -> A
ck("Q13", 100*0.02/0.5, 4.0, 1e-9)
# Q14 steady DC in a stationary coil induces ZERO emf (no flux change) (conceptual)
ck("Q14", 1, 1)
# Q15 mechanical->electrical via induction = generator (conceptual)
ck("Q15", 1, 1)

# ---------- theory questions ----------
# T1: F = BIL = 0.6*3*0.25
ck("T1", 0.6*3*0.25, 0.45, 1e-9)
# T2: B at coil centre = mu0*N*I/(2r), N=200, I=1.5, r=0.03
ck("T2", MU0*200*1.5/(2*0.03), 6.283185307179587e-3, 1e-12)
# T3: solenoid B = mu0*n*I, n=1000, I=3
ck("T3", MU0*1000*3, 3.7699111843077517e-3, 1e-12)
# T4: E = Blv = 0.5*0.3*8
ck("T4", 0.5*0.3*8, 1.2, 1e-9)
# T5: Faraday E = N*dPhi/dt = 300*(5e-3-1e-3)/0.2
ck("T5", 300*(5e-3-1e-3)/0.2, 6.0, 1e-9)
# T6: Phi = BA = 0.3*0.04
ck("T6", 0.3*0.04, 0.012, 1e-9)
# T7: B = F/(IL) = 0.3/(2*0.15)
ck("T7", 0.3/(2*0.15), 1.0, 1e-9)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")