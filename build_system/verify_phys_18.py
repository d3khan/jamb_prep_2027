"""Verify every calculation for Physics 18 — Current Electricity, Circuits,
Bridge & Potentiometer. Run: python verify_phys_18.py  (must print ALL PASS)

Constants: electron charge e = 1.6e-19 C; resistivity of copper rho = 1.7e-8 ohm.m
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

E_CH = 1.6e-19; RHO = 1.7e-8

checks = []
def ck(name, got, expected, tol=1e-6):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: Q = It, I=2 A for 5 min (300 s); electrons n = Q/e
ck("WE1 Q", 2*300, 600.0)
ck("WE1 n", 600/E_CH, 3.75e21, 1e15)
# WE2: Ohm I = V/R = 12/4
ck("WE2", 12/4, 3.0)
# WE3: R = rho L/A, copper rho=1.7e-8, L=2, A=1e-6
ck("WE3", RHO*2/1e-6, 0.034, 1e-9)
# WE4: series 3+6
ck("WE4", 3+6, 9.0)
# WE5: parallel 6||3
ck("WE5", (6*3)/(6+3), 2.0)
# WE6: E=1.5, r=0.5, R=4 -> I=E/(R+r), V=IR=E-Ir
ck("WE6 I", 1.5/(4+0.5), 0.3333333333333333)
ck("WE6 V", (1.5/4.5)*4, 1.3333333333333333)
# WE7: Wheatstone P=4,Q=2,R=6 -> S = Q*R/P
ck("WE7", 2*6/4, 3.0)
# WE8: potentiometer E1=1.5 @ l1=100, l2=40 -> E2 = E1*l2/l1
ck("WE8", 1.5*40/100, 0.6)

# ---------- objective questions ----------
# Q1 SI unit of current = ampere (conceptual)
ck("Q1", 1, 1)
# Q2 Q = It = 3*10 = 30 C (A 0.3 B 3 C 30 D 300) -> C
ck("Q2", 3*10, 30.0)
# Q3 Ohm's law V proportional to I at constant T (conceptual)
ck("Q3", 1, 1)
# Q4 I = V/R = 6/2 = 3 A (A 0.33 B 3 C 8 D 12) -> B
ck("Q4", 6/2, 3.0)
# Q5 SI unit of resistivity = ohm.m (conceptual)
ck("Q5", 1, 1)
# Q6 series 2+3 = 5 (A 1.2 B 5 C 6 D 0.2) -> B
ck("Q6", 2+3, 5.0)
# Q7 parallel 6||3 = 2 (A 9 B 2 C 4.5 D 0.5) -> B
ck("Q7", (6*3)/9, 2.0)
# Q8 1 ohm = V/A (conceptual)
ck("Q8", 1, 1)
# Q9 electrons in Q=1.6 C: n = 1.6/1.6e-19 = 1e19 (A 1e19 B 1e-19 C 1.6e19 D 1e18) -> A
ck("Q9", 1.6/E_CH, 1.0e19, 1e13)
# Q10 terminal voltage V = E - Ir (conceptual)
ck("Q10", 1, 1)
# Q11 Wheatstone at balance: galvanometer current = zero (conceptual)
ck("Q11", 1, 1)
# Q12 potentiometer measures EMF because at balance NO current is drawn (conceptual)
ck("Q12", 1, 1)
# Q13 doubling wire length (same A, material) doubles R (conceptual)
ck("Q13", 1, 1)
# Q14 I = V/R = 220/44 = 5 A (A 0.2 B 5 C 50 D 9680) -> B
ck("Q14", 220/44, 5.0)
# Q15 R proportional to length and 1/A (conceptual)
ck("Q15", 1, 1)

# ---------- theory questions ----------
# T1: 4 A for 2 min -> Q = 480 C, n = 3e21
ck("T1 Q", 4*120, 480.0)
ck("T1 n", 480/E_CH, 3.0e21, 1e15)
# T2: series 4+6=10 across 20 V -> I = 2 A
ck("T2", 20/10, 2.0)
# T3: E=2.0, r=0.5, R=3.5 -> I=0.5, V=1.75
ck("T3 I", 2.0/(3.5+0.5), 0.5)
ck("T3 V", 0.5*3.5, 1.75)
# T4: R = rho L/A = 1.7e-8*5/2e-6
ck("T4", RHO*5/2e-6, 0.0425, 1e-9)
# T5: Wheatstone P=10,Q=20,R=30 -> S = Q*R/P = 60
ck("T5", 20*30/10, 60.0)
# T6: potentiometer E1=1.4 @70, l2=42 -> E2 = 0.84
ck("T6", 1.4*42/70, 0.84)
# T7: 6 + (12||4) = 6+3 = 9 across 18 V -> I = 2 A
ck("T7 R", 6 + (12*4)/16, 9.0)
ck("T7 I", 18/9, 2.0)
# T8: 2||3||6 -> 1/Rp = 1 -> Rp = 1
ck("T8", 1/(1/2 + 1/3 + 1/6), 1.0)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")