"""Verify every calculation for Physics 21 — Simple A.C. Circuits & Reactance.
Run: python verify_phys_21.py  (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

S2 = math.sqrt(2); PI = math.pi

checks = []
def ck(name, got, expected, tol=1e-6):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: I_rms = I0/sqrt2, I0 = 10 A
ck("WE1", 10/S2, 7.071067811865475, 1e-9)
# WE2: V_rms = V0/sqrt2, V0 = 100 V
ck("WE2", 100/S2, 70.71067811865474, 1e-9)
# WE3: X_L = 2*pi*f*L, f=50, L=0.5
ck("WE3", 2*PI*50*0.5, 157.07963267948966, 1e-9)
# WE4: X_C = 1/(2*pi*f*C), f=50, C=10e-6
ck("WE4", 1/(2*PI*50*10e-6), 318.30988618379064, 1e-6)
# WE5: series RL impedance Z = sqrt(R^2 + X_L^2), R=30, X_L=40
ck("WE5", math.sqrt(30**2 + 40**2), 50.0, 1e-9)
# WE6: AC Ohm I = V/Z = 100/50
ck("WE6", 100/50, 2.0, 1e-9)
# WE7: resonance f0 = 1/(2*pi*sqrt(LC)), L=0.1, C=10e-6
ck("WE7", 1/(2*PI*math.sqrt(0.1*10e-6)), 159.15494309189532, 1e-6)
# WE8: transformer Vs = Vp*Ns/Np = 2000*200/1000
ck("WE8", 2000*200/1000, 400.0, 1e-9)

# ---------- objective questions ----------
# Q1 mains frequency = 50 Hz (conceptual)
ck("Q1", 1, 1)
# Q2 T = 1/f = 1/50 = 0.02 s (A 0.02 B 0.2 C 50 D 200) -> A
ck("Q2", 1/50, 0.02, 1e-9)
# Q3 I_rms = 10/sqrt2 = 7.07 A (A 14.1 B 10 C 7.07 D 5) -> C
ck("Q3", 10/S2, 7.071067811865475, 1e-9)
# Q4 reactance is measured in ohms (conceptual)
ck("Q4", 1, 1)
# Q5 X_L = 2*pi*f*L, f=50, L=0.1 = 31.42 ohm (A 15.7 B 31.4 C 62.8 D 3.14) -> B
ck("Q5", 2*PI*50*0.1, 31.415926535897935, 1e-6)
# Q6 X_C = 1/(2*pi*f*C), f=50, C=20e-6 = 159.15 ohm (A 159.2 B 318.3 C 79.6 D 63.7) -> A
ck("Q6", 1/(2*PI*50*20e-6), 159.15494309189532, 1e-6)
# Q7 in a pure inductor voltage LEADS current by 90 deg (conceptual)
ck("Q7", 1, 1)
# Q8 in a pure capacitor current LEADS voltage by 90 deg (conceptual)
ck("Q8", 1, 1)
# Q9 series RL Z = sqrt(6^2+8^2) = 10 ohm (A 14 B 10 C 7 D 48) -> B
ck("Q9", math.sqrt(6**2 + 8**2), 10.0, 1e-9)
# Q10 at resonance X_L = X_C (conceptual)
ck("Q10", 1, 1)
# Q11 f0 = 1/(2*pi*sqrt(LC)), L=0.5, C=5e-6 = 100.66 Hz (A 100.7 B 50.3 C 201 D 159) -> A
ck("Q11", 1/(2*PI*math.sqrt(0.5*5e-6)), 100.65842420897407, 1e-6)
# Q12 transformer Vs = 220*100/500 = 44 V (A 44 B 440 C 1100 D 22) -> A
ck("Q12", 220*100/500, 44.0, 1e-9)
# Q13 DC frequency = 0 Hz (conceptual)
ck("Q13", 1, 1)
# Q14 RMS = equivalent DC heating value (conceptual)
ck("Q14", 1, 1)
# Q15 capacitor blocks DC / passes AC (conceptual)
ck("Q15", 1, 1)

# ---------- theory questions ----------
# T1: I_rms = 14/sqrt2
ck("T1", 14/S2, 9.899494936611665, 1e-9)
# T2: X_L = 2*pi*50*0.3
ck("T2", 2*PI*50*0.3, 94.2477796076938, 1e-6)
# T3: X_C = 1/(2*pi*50*50e-6)
ck("T3", 1/(2*PI*50*50e-6), 63.66197723675813, 1e-6)
# T4: series RLC R=3, X_L=8, X_C=4 -> Z = sqrt(9+16)=5; I=10/5=2
ck("T4 Z", math.sqrt(3**2 + (8-4)**2), 5.0, 1e-9)
ck("T4 I", 10/5, 2.0, 1e-9)
# T5: f0 = 1/(2*pi*sqrt(0.1*20e-6))
ck("T5", 1/(2*PI*math.sqrt(0.1*20e-6)), 112.53953951963825, 1e-6)
# T6: step-up Vs = 220*1000/200
ck("T6", 220*1000/200, 1100.0, 1e-9)
# T7: T = 1/f = 1/100
ck("T7", 1/100, 0.01, 1e-9)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")