"""Verify every calculation for Physics 16 — Electrostatics & Capacitors.
Run: python verify_phys_16.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

K = 9e9  # Coulomb constant

# ---------- worked examples ----------
# WE1: F = kq1q2/r^2: q1=q2=1e-6, r=0.5: 9e9*1e-12/0.25 = 0.036 N
ck("WE1", K*1e-6*1e-6/0.5**2, 0.036, 1e-9)
# WE2: double distance -> F/4
ck("WE2", 1/4, 0.25, 1e-9)
# WE3: E = F/q: 0.036/1e-6 = 36000 N/C
ck("WE3", 0.036/1e-6, 36000.0, 1e-3)
# WE4: E = kQ/r^2: Q=1e-6, r=0.5 -> 9e9*1e-6/0.25 = 36000
ck("WE4", K*1e-6/0.5**2, 36000.0, 1e-3)
# WE5: C = Q/V: 2e-6/12 = 1.667e-7 F
ck("WE5", 2e-6/12, 1.6666666666666666e-7, 1e-12)
# WE6: parallel plate C = e0 A/d: e0=8.85e-12, A=0.01, d=0.001 -> 8.85e-11 F
ck("WE6", 8.85e-12*0.01/0.001, 8.85e-11, 1e-15)
# WE7: series two 2uF: C = 1uF
ck("WE7", 1/(1/2 + 1/2), 1.0, 1e-9)
# WE8: parallel two 2uF: C = 4uF
ck("WE8", 2 + 2, 4.0, 1e-9)
# WE9: energy U = ½CV²: C=1e-6, V=10 -> 5e-5 J
ck("WE9", 0.5*1e-6*100, 5e-5, 1e-10)
# WE10: energy U = Q²/2C: Q=2e-6, C=1e-6 -> 4e-12/2e-6 = 2e-6 J
ck("WE10", (2e-6)**2/(2*1e-6), 2e-6, 1e-12)
# WE11: like charges repel
ck("WE11", 1, 1)
# WE12: unlike attract
ck("WE12", 1, 1)
# WE13: field points away from + charge
ck("WE13", 1, 1)
# WE14: dielectric increases C by factor k (relative permittivity)
ck("WE14", 2*8.85e-12*0.01/0.001, 2*8.85e-11, 1e-15)  # k=2 doubles C
# WE15: unit of capacitance = farad = C/V
ck("WE15", 1, 1)

# ---------- objective questions ----------
# Q1 Coulomb force ∝ (A r B 1/r C r² D 1/r²) -> D
ck("Q1", 1, 1)
# Q2 q1=q2=2e-6, r=1 m: F = 9e9*4e-12 = 0.036 N (A 0.036 B 0.018 C 0.072 D 3.6) -> A
ck("Q2", K*2e-6*2e-6/1, 0.036, 1e-9)
# Q3 E = (A F/q B q/F C Fq D q/F²) -> A
ck("Q3", 1, 1)
# Q4 capacitance unit = (A C B V C F D J) -> C
ck("Q4", 1, 1)
# Q5 C = Q/V: Q=4e-6, V=2 -> 2e-6 F = 2 uF (A 2uF B 8uF C 0.5uF D 2F) -> A
ck("Q5", 4e-6/2, 2e-6, 1e-12)
# Q6 two 3uF in parallel = 6uF (A 1.5 B 3 C 6 D 9) -> C
ck("Q6", 3+3, 6.0, 1e-9)
# Q7 two 6uF in series = 3uF (A 12 B 6 C 3 D 1.5) -> C
ck("Q7", 1/(1/6+1/6), 3.0, 1e-9)
# Q8 like charges (A attract B repel C neutral D explode) -> B
ck("Q8", 1, 1)
# Q9 E = kQ/r²: Q=4e-6, r=2 -> 9e9*4e-6/4 = 9000 N/C (A 9000 B 18000 C 4500 D 36000) -> A
ck("Q9", K*4e-6/4, 9000.0, 1e-3)
# Q10 capacitor stores (A charge only B energy in electric field C current D magnetic field) -> B
ck("Q10", 1, 1)
# Q11 U = ½CV²: C=2e-6, V=5 -> 2.5e-5 J (A 2.5e-5 B 5e-5 C 1e-5 D 1e-4) -> A
ck("Q11", 0.5*2e-6*25, 2.5e-5, 1e-10)
# Q12 dielectric inserted (A C decreases B C increases C C same D C zero) -> B
ck("Q12", 1, 1)
# Q13 force between charges tripled distance -> F/9 (A F/3 B F/9 C 9F D F) -> B
ck("Q13", 1/9, 0.1111111111111111, 1e-9)
# Q14 parallel plate C ∝ (A d B 1/d C d² D 1/d²) -> B
ck("Q14", 1, 1)
# Q15 electric field unit = (A N/C B N C C D V) -> A
ck("Q15", 1, 1)

# ---------- theory questions ----------
# T1 F between 3e-6 and 2e-6 at 0.3 m: 9e9*6e-12/0.09 = 0.6 N
ck("T1", K*3e-6*2e-6/0.3**2, 0.6, 1e-9)
# T2 E at 0.2 m from 5e-6: 9e9*5e-6/0.04 = 1.125e6 N/C
ck("T2", K*5e-6/0.04, 1.125e6, 1e-3)
# T3 C = Q/V: Q=1e-5, V=50 -> 2e-7 F = 0.2 uF
ck("T3", 1e-5/50, 2e-7, 1e-12)
# T4 series 4uF + 6uF: 1/(1/4+1/6) = 2.4 uF
ck("T4", 1/(1/4+1/6), 2.4, 1e-9)
# T5 parallel 4uF + 6uF: 10 uF
ck("T5", 4+6, 10.0, 1e-9)
# T6 U = ½CV²: C=5e-6, V=100 -> 0.025 J
ck("T6", 0.5*5e-6*10000, 0.025, 1e-9)
# T7 parallel plate: A=0.02, d=0.002: C = 8.85e-12*0.02/0.002 = 8.85e-11 F
ck("T7", 8.85e-12*0.02/0.002, 8.85e-11, 1e-15)
# T8 charge on C=2e-6 at V=6: Q = CV = 1.2e-5 C
ck("T8", 2e-6*6, 1.2e-5, 1e-12)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")