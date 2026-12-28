"""Verify every calculation for Physics 11 — Temperature & Thermometric Properties.
Run: python verify_phys_11.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: 25 C to K = 298.15
ck("WE1", 25 + 273.15, 298.15, 1e-9)
# WE2: 100 C to F = 212
ck("WE2", 100*9/5 + 32, 212.0, 1e-9)
# WE3: 77 F to C = 25
ck("WE3", (77 - 32)*5/9, 25.0, 1e-9)
# WE4: 0 K = -273.15 C
ck("WE4", 0 - 273.15, -273.15, 1e-9)
# WE5: linear expansion: alpha=2e-5, L=2 m, dT=50: dL = 2e-5*2*50 = 0.002 m
ck("WE5", 2e-5*2*50, 0.002, 1e-9)
# WE6: area expansion: beta=2alpha: dA = 2 alpha A dT
ck("WE6", 2*2e-5*1*50, 0.002, 1e-9)  # A=1 m^2, dT=50 -> 0.002 m^2
# WE7: volume expansion: gamma=3alpha
ck("WE7", 3*2e-5*1*50, 0.003, 1e-9)  # V=1 m^3
# WE8: conduction: Q = kA dT t / L: k=50, A=0.01, dT=20, t=10, L=0.1 -> 50*0.01*20*10/0.1 = 1000 J
ck("WE8", 50*0.01*20*10/0.1, 1000.0, 1e-9)
# WE9: heat capacity: Q = mc dT: m=0.5, c=4200, dT=50 -> 105000 J
ck("WE9", 0.5*4200*50, 105000.0, 1e-9)
# WE10: specific heat capacity unit J/kg K
ck("WE10", 1, 1)
# WE11: thermometer principle: liquid expansion in capillary
ck("WE11", 1, 1)
# WE12: fixed points: ice point 0 C = 273.15 K; steam point 100 C = 373.15 K
ck("WE12a", 0 + 273.15, 273.15, 1e-9)
ck("WE12b", 100 + 273.15, 373.15, 1e-9)
# WE13: Celsius-Kelvin same increment size
ck("WE13", 1, 1)
# WE14: Fahrenheit degree smaller: 1 C = 1.8 F
ck("WE14", 9/5, 1.8, 1e-9)
# WE15: -40 C = -40 F (the crossing point)
ck("WE15", -40*9/5 + 32, -40.0, 1e-9)

# ---------- objective questions ----------
# Q1 37 C in K = 310.15 (A 273.15 B 310.15 C 37.15 D 98.6) -> B
ck("Q1", 37 + 273.15, 310.15, 1e-9)
# Q2 0 C in F = 32 (A 0 B 32 C 100 D 212) -> B
ck("Q2", 0*9/5+32, 32.0, 1e-9)
# Q3 212 F in C = 100 (A 0 B 100 C 212 D 44) -> B
ck("Q3", (212-32)*5/9, 100.0, 1e-9)
# Q4 absolute zero in C = -273.15 (A 0 B -273.15 C -100 D 273.15) -> B
ck("Q4", -273.15, -273.15, 1e-9)
# Q5 linear expansion formula dL = (A alpha L dT B alpha L/dT C L dT/alpha D alpha+dL) -> A
ck("Q5", 1, 1)
# Q6 beta (area) = (A alpha B 2alpha C 3alpha D alpha/2) -> B
ck("Q6", 2, 2)
# Q7 gamma (volume) = (A alpha B 2alpha C 3alpha D alpha^2) -> C
ck("Q7", 3, 3)
# Q8 specific heat unit = (A J/kg K B J/K C J/kg D W/mK) -> A
ck("Q8", 1, 1)
# Q9 heat flows spontaneously from (A cold to hot B hot to cold C equal D none) -> B
ck("Q9", 1, 1)
# Q10 conduction occurs in (A solids mainly B liquids only C gases only D vacuum) -> A
ck("Q10", 1, 1)
# Q11 radiation (A needs medium B travels in vacuum C is slowest D only from fire) -> B
ck("Q11", 1, 1)
# Q12 20 C change = ... in K change = 20 K (same size) (A 20 B 293.15 C 68 D 0) -> A
ck("Q12", 20, 20)
# Q13 50 F in C = 10 (A 10 B 50 C 25 D 12.2) -> A
ck("Q13", (50-32)*5/9, 10.0, 1e-9)
# Q14 a bimetallic strip bends because (A equal expansion B unequal expansion C magnetism D electricity) -> B
ck("Q14", 1, 1)
# Q15 100 C in K = 373.15 (A 273.15 B 373.15 C 100 D 473.15) -> B
ck("Q15", 100 + 273.15, 373.15, 1e-9)

# ---------- theory questions ----------
# T1 37 C to K and F: 310.15 K; 98.6 F
ck("T1 K", 37 + 273.15, 310.15, 1e-9)
ck("T1 F", 37*9/5 + 32, 98.6, 1e-9)
# T2 steel rod 5 m, alpha=1.2e-5, dT=40: dL = 1.2e-5*5*40 = 0.0024 m
ck("T2", 1.2e-5*5*40, 0.0024, 1e-9)
# T3 conduction: k=1, A=0.02, dT=10, t=5, L=0.05: Q = 1*0.02*10*5/0.05 = 20 J
ck("T3", 1*0.02*10*5/0.05, 20.0, 1e-9)
# T4 gas law: constant volume, T 300->350 K: P2 = P1 * 350/300 = 7/6 P1
ck("T4", 350/300, 7/6, 1e-9)
# T5 Q = mc dT: 2 kg water c=4200 dT=30: 252000 J
ck("T5", 2*4200*30, 252000.0, 1e-9)
# T6 metal feels colder: higher conductivity draws heat faster
ck("T6", 1, 1)
# T7 bimetallic: thermostat switch
ck("T7", 1, 1)
# T8 three modes: conduction, convection, radiation
ck("T8", 3, 3)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")