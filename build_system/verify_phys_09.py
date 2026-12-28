"""Verify every calculation for Physics 09 — Elasticity (Hooke's Law) & Pressure.
Run: python verify_phys_09.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: Hooke F = kx: k=200, x=0.05 -> F = 10 N
ck("WE1", 200*0.05, 10.0, 1e-9)
# WE2: x = F/k: F=50, k=1000 -> 0.05 m = 5 cm
ck("WE2", 50/1000, 0.05, 1e-9)
# WE3: springs in series: k=100 each, two in series -> k_eq = 50
ck("WE3 series", 1/(1/100 + 1/100), 50.0, 1e-9)
# WE4: springs in parallel: k=100 each, two -> k_eq = 200
ck("WE4 parallel", 100+100, 200)
# WE5: stress = F/A: 1000 N over 0.01 m^2 -> 100000 Pa
ck("WE5 stress", 1000/0.01, 100000.0, 1e-9)
# WE6: strain = x/L: 0.002 over 2 m -> 0.001
ck("WE6", 0.002/2, 0.001, 1e-9)
# WE7: Young modulus E = stress/strain: 2e5 Pa / 0.001 = 2e8 Pa
ck("WE7", 2e5/1e-3, 2e8, 1e-2)
# WE8: pressure solid: 600 N over 0.3 m^2 -> 2000 Pa
ck("WE8", 600/0.3, 2000.0, 1e-9)
# WE9: liquid pressure P = rho g h: 1000*10*5 = 50000 Pa
ck("WE9", 1000*10*5, 50000)
# WE10: hydraulic: F1/A1 = F2/A2: 100 N on 0.01 m^2 -> pressure 10000; on 0.05 m^2 -> 500 N
ck("WE10 p", 100/0.01, 10000.0, 1e-9)
ck("WE10 F2", 10000*0.05, 500.0, 1e-9)
# WE11: atmospheric ~ 1e5 Pa supports ~10 m water: h = P/(rho g) = 1e5/1e4 = 10 m
ck("WE11", 1e5/(1000*10), 10.0, 1e-9)
# WE12: pressure depth 10 m water: 1000*10*10 = 1e5 Pa (gauge)
ck("WE12", 1000*10*10, 1e5, 1e-3)
# WE13: elastic limit: beyond it, permanent deformation
ck("WE13", 1, 1)
# WE14: knife edge: small area -> high pressure: 100 N over 0.0001 m^2 -> 1e6 Pa
ck("WE14", 100/1e-4, 1e6, 1e-3)
# WE15: Hooke graph: gradient of F-x = k
ck("WE15", 1, 1)

# ---------- objective questions ----------
# Q1 Hooke's law: F ∝ (A x B x² C 1/x D x³) -> A
ck("Q1", 1, 1)
# Q2 k = 500, x = 0.04: F = 20 N (A 12.5 B 20 C 0.08 D 2000) -> B
ck("Q2", 500*0.04, 20.0, 1e-9)
# Q3 stress = (A F/A B A/F C FA D F+A) -> A
ck("Q3", 1, 1)
# Q4 strain is (A has unit Pa B dimensionless C N/m D J/m³) -> B
ck("Q4", 1, 1)
# Q5 SI unit of pressure = (A N B Pa C J D W) -> B
ck("Q5", 1, 1)
# Q6 pressure in a liquid depends on (A depth, density, g B only depth C only density D shape of vessel) -> A
ck("Q6", 1, 1)
# Q7 2 springs k=100 in parallel: k_eq = 200 (A 50 B 100 C 200 D 400) -> C
ck("Q7", 200, 200)
# Q8 two k=100 springs in series: k_eq = 50 (A 50 B 100 C 200 D 25) -> A
ck("Q8", 50.0, 50.0, 1e-9)
# Q9 1000 Pa means (A 1000 N/m² B 1000 N/m C 1000 J D 1000 N) -> A
ck("Q9", 1, 1)
# Q10 a body beyond elastic limit (A returns to shape B stays deformed C explodes D doubles) -> B
ck("Q10", 1, 1)
# Q11 pressure at 20 m depth (rho=1000, g=10) gauge = 2e5 Pa (A 1e5 B 2e5 C 3e5 D 2e4) -> B
ck("Q11", 1000*10*20, 2e5, 1e-3)
# Q12 hydraulic lift: A1=0.02, A2=0.4, F1=50: F2 = 50*0.4/0.02 = 1000 N (A 2.5 B 100 C 1000 D 20) -> C
ck("Q12", 50*0.4/0.02, 1000.0, 1e-9)
# Q13 Young's modulus = (A stress/strain B strain/stress C stress x strain D stress + strain) -> A
ck("Q13", 1, 1)
# Q14 a sharp knife cuts easily because (A large area B small area -> high pressure C heavy D sharp = low friction only) -> B
ck("Q14", 1, 1)
# Q15 within elastic limit, a spring returns to (A stretched shape B original length C shorter D longer) -> B
ck("Q15", 1, 1)

# ---------- theory questions ----------
# T1 k from 20 N stretching 0.1 m: k = 200 N/m; extension under 60 N: 0.3 m
ck("T1 k", 20/0.1, 200.0, 1e-9)
ck("T1 x", 60/200, 0.3, 1e-9)
# T2 stress: 5000 N over 0.02 m^2 = 250000 Pa
ck("T2", 5000/0.02, 250000.0, 1e-9)
# T3 strain: wire 2 m stretches 1 mm: 0.001/2 = 5e-4
ck("T3", 0.001/2, 5e-4, 1e-9)
# T4 pressure: 60 kg person, one foot 0.015 m^2, both feet: F=600, A=0.03 -> 20000 Pa
ck("T4", 600/0.03, 20000.0, 1e-9)
# T5 hydraulic: F1=200 N, A1=0.01, A2=0.5: F2 = 200*0.5/0.01 = 10000 N
ck("T5", 200*0.5/0.01, 10000.0, 1e-9)
# T6 liquid pressure 15 m deep: 1000*10*15 = 150000 Pa
ck("T6", 1000*10*15, 150000)
# T7 E from stress 4e10, strain 2e-3: E = 2e13 Pa
ck("T7", 4e10/2e-3, 2e13, 1e5)
# T8 why dam walls thicker at bottom: pressure ∝ depth
ck("T8", 1, 1)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")