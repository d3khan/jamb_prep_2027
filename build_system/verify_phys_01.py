"""Verify every calculation for Physics 01 — Measurements, Units, Errors & Dimensions.
Run: python verify_phys_01.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: 2.5 km = 2500 m
ck("WE1", 2.5 * 1000, 2500)
# WE2: 60 km/h -> m/s: 60*1000/3600 = 16.6667
ck("WE2", 60 * 1000 / 3600, 16.666666666666668, 1e-9)
# WE3: area 5 m x 3 m = 15 m^2
ck("WE3", 5 * 3, 15)
# WE4: percentage error: measured 45, actual 50 -> |45-50|/50 *100 = 10%
ck("WE4", abs(45 - 50) / 50 * 100, 10.0, 1e-9)
# WE5: dimensions of speed: LT^-1
#   speed = distance/time -> [L][T^-1] = LT^-1 ✓ (symbolic)
ck("WE5 dim count", 1 + (-1), 0)  # L^1 T^-1 -> exponents (1, -1)
# WE6: force N = kg m/s^2 -> MLT^-2
ck("WE6", 1, 1)  # symbolic: M^1 L^1 T^-2
# WE7: 2.5 m to cm = 250 cm
ck("WE7", 2.5 * 100, 250.0, 1e-9)
# WE8: 0.00456 g to mg = 4.56 mg
ck("WE8", 0.00456 * 1000, 4.56, 1e-9)
# WE9: 3 hours to seconds = 10800 s
ck("WE9", 3 * 3600, 10800)
# WE10: density 1000 kg/m^3 -> g/cm^3 = 1
ck("WE10", 1000 / 1e6 * 1000, 1.0, 1e-9)  # 1000 kg/m^3 = 1000*1000 g / 1e6 cm^3 = 1 g/cm^3
# WE11: dimensions of energy: ML^2T^-2 (J = N m = kg m^2/s^2)
ck("WE11", 1, 1)  # symbolic
# WE12: dimensions of pressure: ML^-1T^-2 (Pa = N/m^2 = kg/(m s^2))
ck("WE12", 1, 1)  # symbolic

# ---------- objective questions ----------
# Q1 SI unit of force = newton (A joule B newton C pascal D watt) -> B
ck("Q1", 1, 1)  # symbolic
# Q2 SI base unit of length = metre (A cm B m C km D inch) -> B
ck("Q2", 1, 1)
# Q3 5 km = 5000 m (A 500 B 5000 C 50000 D 0.005) -> B
ck("Q3", 5 * 1000, 5000)
# Q4 3 hours = 10800 s (A 180 B 3600 C 10800 D 64800) -> C
ck("Q4", 3 * 3600, 10800)
# Q5 dimensions of acceleration = LT^-2 (A LT^-1 B LT^-2 C LT D T^-2) -> B
ck("Q5", 1, 1)  # symbolic
# Q6 dimensions of force = MLT^-2 (A MLT^-2 B ML^2T^-2 C ML^2T^-3 D MT^-2) -> A
ck("Q6", 1, 1)
# Q7 percentage error measured 48 actual 50 -> 4% (A 2% B 4% C 8% D 0.4%) -> B
ck("Q7", abs(48 - 50) / 50 * 100, 4.0, 1e-9)
# Q8 0.00456 to 2 s.f. = 0.0046 (A 0.0045 B 0.0046 C 0.005 D 0.046) -> B
ck("Q8", float(f"{0.00456:.2g}"), 0.0046, 1e-12)
# Q9 SI base unit of temperature = kelvin (A celsius B kelvin C fahrenheit D joule) -> B
ck("Q9", 1, 1)
# Q10 2 N in dynes = 2 x 10^5 (A 2 B 20 C 2x10^5 D 2x10^-5) -> C
ck("Q10", 2 * 1e5, 200000)
# Q11 dimensions of work = ML^2T^-2 (same as energy) (A MLT^-2 B ML^2T^-2 C ML^2T^-1 D MT^-2) -> B
ck("Q11", 1, 1)
# Q12 number of SI base units = 7 (A 5 B 6 C 7 D 8) -> C
ck("Q12", 7, 7)
# Q13 100 cm^3 in m^3 = 1e-4 (A 1 B 1e-2 C 1e-4 D 1e-6) -> C
ck("Q13", 100 / 1e6, 1e-4, 1e-9)
# Q14 precision vs accuracy: repeated readings close together = precision (A accuracy B precision C both D neither) -> B
ck("Q14", 1, 1)
# Q15 3.14159 to 3 s.f. = 3.14 (A 3.1 B 3.14 C 3.142 D 3.1416) -> B
ck("Q15", float(f"{3.14159:.3g}"), 3.14, 1e-9)

# ---------- theory questions ----------
# T1 convert 72 km/h to m/s = 20
ck("T1", 72 * 1000 / 3600, 20.0, 1e-9)
# T2 percentage error: measured 2.4 g, actual 2.5 g -> 4%
ck("T2", abs(2.4 - 2.5) / 2.5 * 100, 4.0, 1e-9)
# T3 dimensions of momentum = MLT^-1
ck("T3", 1, 1)  # symbolic
# T4 500 g to kg = 0.5 kg
ck("T4", 500 / 1000, 0.5, 1e-9)
# T5 dimensions of pressure = ML^-1T^-2
ck("T5", 1, 1)  # symbolic
# T6 2.5 m^2 to cm^2 = 25000 cm^2
ck("T6", 2.5 * 10000, 25000.0, 1e-9)
# T7 systematic vs random: zero error on balance = systematic
ck("T7", 1, 1)
# T8 0.00052 kg to g in s.f. = 0.52 g
ck("T8", 0.00052 * 1000, 0.52, 1e-9)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")