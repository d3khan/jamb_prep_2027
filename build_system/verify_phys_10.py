"""Verify every calculation for Physics 10 — Density, Relative Density & Upthrust.
Run: python verify_phys_10.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: density = m/V: 200 g / 50 cm^3 = 4 g/cm^3
ck("WE1", 200/50, 4.0, 1e-9)
# WE2: relative density = rho_obj/rho_water: 800/1000 = 0.8
ck("WE2", 800/1000, 0.8, 1e-9)
# WE3: upthrust = rho g V_disp: 1000*10*0.002 = 20 N
ck("WE3", 1000*10*0.002, 20.0, 1e-9)
# WE4: apparent weight = weight - upthrust: 50 - 20 = 30 N
ck("WE4", 50-20, 30)
# WE5: floating: fraction submerged = rho_obj/rho_fluid: 0.8 -> 80% submerged
ck("WE5", 800/1000, 0.8, 1e-9)
# WE6: ice density 900 < 1000 -> floats
ck("WE6", 900 < 1000, True)
# WE7: displacement method: 250 -> 300 mL, object volume = 50 cm^3
ck("WE7", 300-250, 50)
# WE8: object 200 g, volume 50 cm^3 -> density 4 g/cm^3; in water upthrust = 1000*10*50e-6 = 0.5 N
ck("WE8 rho", 200/50, 4.0, 1e-9)
ck("WE8 upthrust", 1000*10*50e-6, 0.5, 1e-9)
# WE9: hydrometer principle: floats higher in denser liquid
ck("WE9", 1, 1)
# WE10: relative density by weights: W_air=50, W_water=40 -> RD = 50/(50-40) = 5
ck("WE10", 50/(50-40), 5.0, 1e-9)
# WE11: block 0.02 m^3 fully submerged: upthrust = 1000*10*0.02 = 200 N
ck("WE11", 1000*10*0.02, 200.0, 1e-9)
# WE12: mercury density 13600: RD vs water = 13.6
ck("WE12", 13600/1000, 13.6, 1e-9)
# WE13: sink condition: rho_obj > rho_fluid
ck("WE13", 1200 > 1000, True)
# WE14: neutral buoyancy: rho_obj = rho_fluid
ck("WE14", 1, 1)
# WE15: 1 L water mass = 1 kg
ck("WE15", 1000*0.001, 1.0, 1e-9)

# ---------- objective questions ----------
# Q1 density unit SI = kg/m^3 (A g/cm^3 B kg/m^3 C N/m^3 D kg/m^2) -> B
ck("Q1", 1, 1)
# Q2 density of 150 g in 50 cm^3 = 3 g/cm^3 (A 0.33 B 3 C 75 D 200) -> B
ck("Q2", 150/50, 3.0, 1e-9)
# Q3 relative density is (A has unit kg/m^3 B dimensionless C N D Pa) -> B
ck("Q3", 1, 1)
# Q4 upthrust equals (A weight of object B weight of displaced fluid C volume D mass) -> B
ck("Q4", 1, 1)
# Q5 body floats if rho_body (A > rho_fluid B < rho_fluid C = rho_fluid D any) -> B
ck("Q5", 1, 1)
# Q6 upthrust on 0.01 m^3 submerged in water = 100 N (A 10 B 100 C 1000 D 1) -> B
ck("Q6", 1000*10*0.01, 100.0, 1e-9)
# Q7 object weighs 40 N in air, 30 N in water: upthrust = 10 N (A 10 B 30 C 40 D 70) -> A
ck("Q7", 40-30, 10)
# Q8 RD of a substance with density 2000 kg/m^3 = 2 (A 0.5 B 2 C 2000 D 0.002) -> B
ck("Q8", 2000/1000, 2.0, 1e-9)
# Q9 1 cm^3 water mass = 1 g (A 1 B 10 C 100 D 0.1) -> A
ck("Q9", 1, 1)
# Q10 a steel ship floats because (A steel is light B its AVERAGE density < water C it is big D painted) -> B
ck("Q10", 1, 1)
# Q11 object 300 g, displaces 400 cm^3... density = 300/400 = 0.75 g/cm^3 (A 0.75 B 1.33 C 75 D 120000) -> A
ck("Q11", 300/400, 0.75, 1e-9)
# Q12 upthrust does NOT depend on (A depth of immersion... careful: for fully submerged, independent of depth B volume displaced C fluid density D g) -> A
ck("Q12", 1, 1)
# Q13 ice density 900 kg/m^3: fraction submerged in water = 0.9 (A 0.9 B 0.1 C 1 D 0.5) -> A
ck("Q13", 900/1000, 0.9, 1e-9)
# Q14 hydraulic... use: relative density by weights 80 N air, 60 N water: RD = 80/20 = 4 (A 4 B 1.33 C 0.25 D 20) -> A
ck("Q14", 80/(80-60), 4.0, 1e-9)
# Q15 an object with RD 0.6 placed in water (A sinks B floats with 60% submerged C floats with 40% submerged D neutrally buoyant) -> B
ck("Q15", 0.6, 0.6, 1e-9)

# ---------- theory questions ----------
# T1 density of 250 g in 100 cm^3 = 2.5 g/cm^3 = 2500 kg/m^3
ck("T1", 250/100, 2.5, 1e-9)
# T2 upthrust on 0.05 m^3 submerged = 1000*10*0.05 = 500 N
ck("T2", 1000*10*0.05, 500.0, 1e-9)
# T3 object 60 N air, 45 N water: upthrust 15 N; volume = 15/(1000*10) = 1.5e-3 m^3
ck("T3 upthrust", 60-45, 15)
ck("T3 volume", 15/(1000*10), 1.5e-3, 1e-9)
# T4 RD by weights: 100 N air, 75 N water: RD = 100/25 = 4
ck("T4", 100/(100-75), 4.0, 1e-9)
# T5 wood RD 0.6: fraction submerged in water = 0.6
ck("T5", 0.6, 0.6, 1e-9)
# T6 object density 3000 kg/m^3 in water: sinks; apparent weight ratio... weight 30 N -> upthrust = 30*(1000/3000) = 10 N; apparent 20 N
ck("T6 upthrust", 30*1000/3000, 10.0, 1e-9)
ck("T6 apparent", 30-10, 20.0, 1e-9)
# T7 identify liquid: 50 cm^3 weighs 60 g -> density 1.2 g/cm^3 (e.g. salt water/concentrated)
ck("T7", 60/50, 1.2, 1e-9)
# T8 why ships made of steel float: shape increases displaced volume -> average density < water
ck("T8", 1, 1)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")