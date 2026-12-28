"""Verify every calculation for Physics 19 — Electrical Energy, Power & House Wiring.
Run: python verify_phys_19.py  (must print ALL PASS)

Constants: 1 kWh = 3.6e6 J; tariff used in cost problems = 50 (currency units per kWh).
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

KWH = 3.6e6; RATE = 50.0

checks = []
def ck(name, got, expected, tol=1e-6):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: 2 kW heater at 220 V -> I = P/V, R = V^2/P
ck("WE1 I", 2000/220, 9.090909090909092, 1e-6)
ck("WE1 R", 220**2/2000, 24.2)
# WE2: 2 kW for 3 h -> E = Pt = 6 kWh = 2.16e7 J
ck("WE2 kWh", 2*3, 6.0)
ck("WE2 J", 6*KWH, 2.16e7, 1.0)
# WE3: cost of 6 kWh at 50/kWh
ck("WE3", 6*RATE, 300.0)
# WE4: E = I^2 R t = 2^2 * 10 * 300
ck("WE4", 2**2*10*300, 12000.0)
# WE6: P = V^2/R = 200^2/100
ck("WE6", 200**2/100, 400.0)
# WE7: I = P/V = 60/240
ck("WE7", 60/240, 0.25)
# WE8: transmission 100 kW at 2000 V vs 200 V (R = 1 ohm line)
ck("WE8 I_hi", 100000/2000, 50.0)
ck("WE8 I_lo", 100000/200, 500.0)
ck("WE8 loss_hi", (100000/2000)**2*1, 2500.0)
ck("WE8 loss_lo", (100000/200)**2*1, 250000.0)
ck("WE8 ratio", ((100000/200)**2)/((100000/2000)**2), 100.0)

# ---------- objective questions ----------
# Q1 commercial unit of electrical energy = kWh (conceptual)
ck("Q1", 1, 1)
# Q2 P = VI = 12*2 = 24 W (A 24 B 6 C 60 D 14) -> A
ck("Q2", 12*2, 24.0)
# Q3 1 kWh = 3.6e6 J (conceptual)
ck("Q3", 1, 1)
# Q4 E = Pt = 100*10 = 1000 J (A 1000 B 10 C 100 D 10000) -> A
ck("Q4", 100*10, 1000.0)
# Q5 SI unit of electrical power = watt (conceptual)
ck("Q5", 1, 1)
# Q6 fuse is in SERIES with the LIVE wire (conceptual)
ck("Q6", 1, 1)
# Q7 earth wire carries leakage to ground (safety) (conceptual)
ck("Q7", 1, 1)
# Q8 domestic appliances are wired in PARALLEL (conceptual)
ck("Q8", 1, 1)
# Q9 I = P/V = 60/240 = 0.25 A (A 0.25 B 4 C 14400 D 2.5) -> A
ck("Q9", 60/240, 0.25)
# Q10 E = I^2 R t = 2^2*10*300 = 12000 J (A 600 B 6000 C 12000 D 60000) -> C
ck("Q10", 2**2*10*300, 12000.0)
# Q11 live wire colour (modern IEC) = brown (conceptual)
ck("Q11", 1, 1)
# Q12 high-voltage transmission reduces current and I^2R loss (conceptual)
ck("Q12", 1, 1)
# Q13 P = V^2/R = 200^2/100 = 400 W (A 0.5 B 2 C 20000 D 400) -> D
ck("Q13", 200**2/100, 400.0)
# Q14 fuse melts to break the circuit on overcurrent (conceptual)
ck("Q14", 1, 1)
# Q15 electricity bills are measured in kWh ("units") (conceptual)
ck("Q15", 1, 1)

# ---------- theory questions ----------
# T1: 2 kW kettle for 0.5 h -> 1 kWh = 3.6e6 J
ck("T1 kWh", 2*0.5, 1.0)
ck("T1 J", 1*KWH, 3.6e6, 1.0)
# T2: cost of 250 kWh at 50/kWh
ck("T2", 250*RATE, 12500.0)
# T3: 1 kW at 250 V -> I = 4 A, R = 62.5 ohm
ck("T3 I", 1000/250, 4.0)
ck("T3 R", 250**2/1000, 62.5)
# T4: E = I^2 R t = 3^2*5*120
ck("T4", 3**2*5*120, 5400.0)
# T5: 1 kW at 240 V -> I = 4.1667 A (fuse 5 A)
ck("T5", 1000/240, 4.166666666666667, 1e-6)
# T7: bulb 240 V 60 W -> R = 960 ohm; 10 h -> 0.6 kWh = 2.16e6 J
ck("T7 R", 240**2/60, 960.0)
ck("T7 kWh", 60*10/1000, 0.6)
ck("T7 J", 0.6*KWH, 2.16e6, 1.0)
# T8: 10 bulbs x 40 W x 5 h x 30 d -> 60 kWh, cost 3000
ck("T8 P", 10*40, 400.0)
ck("T8 kWh", 0.4*5*30, 60.0)
ck("T8 cost", 60*RATE, 3000.0)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")