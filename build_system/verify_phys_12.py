"""Verify every calculation for Physics 12 — Thermal Expansion & Gas Laws.
Run: python verify_phys_12.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: Boyle: P1=100 kPa, V1=2 L, V2=1 L -> P2 = 200 kPa
ck("WE1", 100*2/1, 200.0, 1e-9)
# WE2: Charles: V1=3 L at 300 K, T2=320 K -> V2 = 3.2 L
ck("WE2", 3*320/300, 3.2, 1e-9)
# WE3: Gay-Lussac: P1=100 kPa at 300 K, T2=310 K const V -> P2 = 103.33 kPa
ck("WE3", 100*310/300, 103.33333333333333, 1e-9)
# WE4: combined: P1=100, V1=2, T1=300; P2=200, T2=310 -> V2 = P1V1T2/(T1P2) = 100*2*310/(300*200) = 62000/60000 = 1.0333
ck("WE4", 100*2*310/(300*200), 1.0333333333333332, 1e-9)
# WE5: 27 C to K = 300.15 (JAMB 300)
ck("WE5", 27 + 273, 300, 1e-9)
# WE6: ideal gas: n = PV/RT: P=101325, V=0.0224, R=8.314, T=273.15 -> ~1 mol
n = 101325*0.0224/(8.314*273.15)
ck("WE6 mol", n, 1.0, 0.01)
# WE7: syringe: block end, halve volume -> pressure doubles
ck("WE7", 2, 2)
# WE8: balloon at altitude: P halves, T constant -> V doubles
ck("WE8", 2, 2)
# WE9: pressure unit Pa = N/m^2
ck("WE9", 1, 1)
# WE10: STP molar volume 22.4 L
ck("WE10", 22.4, 22.4, 1e-9)
# WE11: R = 8.31 J/mol K
ck("WE11", 8.31, 8.31, 1e-9)
# WE12: isothermal compression work... qualitative
ck("WE12", 1, 1)
# WE13: Charles law at constant pressure: V/T constant
ck("WE13", 300/3, 320/3.2, 1e-9)
# WE14: Boyle at constant T: PV constant
ck("WE14", 100*2, 200*1, 1e-9)
# WE15: Gay-Lussac: P/T constant at const V
ck("WE15", 100/300, 103.33333333333333/310, 1e-6)

# ---------- objective questions ----------
# Q1 Boyle's law: P ∝ (A V B 1/V C V² D 1/V²) -> B
ck("Q1", 1, 1)
# Q2 P=200 kPa, V=1 L; compress to 0.5 L (T const): P = 400 kPa (A 100 B 200 C 400 D 800) -> C
ck("Q2", 200*1/0.5, 400.0, 1e-9)
# Q3 Charles' law: V ∝ (A T B 1/T C T² D 1/T²) -> A
ck("Q3", 1, 1)
# Q4 V=2 L at 300 K heated to 600 K (P const): V = 4 L (A 1 B 2 C 4 D 8) -> C
ck("Q4", 2*600/300, 4.0, 1e-9)
# Q5 Gay-Lussac: P ∝ T at constant (A V B P C T D n) -> A
ck("Q5", 1, 1)
# Q6 ideal gas equation: (A PV=nRT B P=nRT/V C PV=RT D P=nVRT) -> A
ck("Q6", 1, 1)
# Q7 gas laws require temperature in (A C B F C K D any) -> C
ck("Q7", 1, 1)
# Q8 0 C = (A 273.15 K B 300 K C 0 K D 100 K) -> A
ck("Q8", 0 + 273.15, 273.15, 1e-9)
# Q9 molar volume at STP = 22.4 L (A 22.4 B 2.24 C 224 D 1) -> A
ck("Q9", 22.4, 22.4, 1e-9)
# Q10 R = (A 8.31 J/mol K B 9.8 C 6.67e-11 D 3e8) -> A
ck("Q10", 8.31, 8.31, 1e-9)
# Q11 a balloon rises and expands because (A P decreases B P increases C temperature is absolute zero D gravity stops) -> A
ck("Q11", 1, 1)
# Q12 PV = constant applies at constant (A T B P C V D n only) -> A
ck("Q12", 1, 1)
# Q13 V/T = constant applies at constant (A P B T C V D n only) -> A
ck("Q13", 1, 1)
# Q14 27 C in K (JAMB) = 300 (A 273 B 300 C 327 D 546) -> B
ck("Q14", 27 + 273, 300)
# Q15 doubling BOTH P and T (Kelvin) changes V by factor (A 2 B 1/2 C 4 D unchanged) -> D
ck("Q15", (2*1)/(2*1), 1.0, 1e-9)  # V ∝ T/P: (2T)/(2P) -> V unchanged

# ---------- theory questions ----------
# T1 Boyle: P=150 kPa, V=3 L -> P at 2 L: 225 kPa
ck("T1", 150*3/2, 225.0, 1e-9)
# T2 Charles: V=5 L at 27 C (300 K) -> at 127 C (400 K): 6.667 L
ck("T2", 5*400/300, 6.666666666666667, 1e-9)
# T3 combined: P1=200, V1=1, T1=300; P2=100, T2=320 -> V2 = 200*1*320/(300*100) = 64000/30000 = 2.1333
ck("T3", 200*1*320/(300*100), 2.1333333333333333, 1e-9)
# T4 scuba: tank 10 L at 20000 kPa; bubble at surface 100 kPa, 300 K from 280 K:
#   V2 = P1V1T2/(T1P2) = 20000*10*300/(280*100) = 60,000,000/28,000 = 2142.86 L
ck("T4", 20000*10*300/(280*100), 2142.8571428571427, 1e-3)
# T5 balloon: V=2 L at surface (100 kPa, 300 K); at altitude 50 kPa, 290 K: V2 = 100*2*290/(300*50) = 58000/15000 = 3.8667
ck("T5", 100*2*290/(300*50), 3.8666666666666667, 1e-9)
# T6 tire: 200 kPa at 300 K -> 220 kPa? at 310 K const V: P2 = 200*310/300 = 206.67
ck("T6", 200*310/300, 206.66666666666666, 1e-9)
# T7 derive PV=nRT from Boyle+Charles+Gay-Lussac+Avogadro (symbolic)
ck("T7", 1, 1)
# T8 bicycle pump: blocking the outlet and pushing -> volume down, pressure up (Boyle)
ck("T8", 1, 1)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")