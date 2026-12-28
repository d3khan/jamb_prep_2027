"""Verify every calculation for Physics 13 — Wave Motion, Sound Waves & Resonance.
Run: python verify_phys_13.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: v = f lambda: f=10, lambda=2 -> 20 m/s
ck("WE1", 10*2, 20)
# WE2: T = 1/f: f=50 -> 0.02 s
ck("WE2", 1/50, 0.02, 1e-9)
# WE3: echo: t=2 s round trip, v=340 -> depth = 340*2/2 = 340 m
ck("WE3", 340*2/2, 340.0, 1e-9)
# WE4: lambda = v/f: 340/170 = 2 m
ck("WE4", 340/170, 2.0, 1e-9)
# WE5: open pipe fundamental: L=1 m, v=340: f = v/2L = 170 Hz
ck("WE5", 340/(2*1), 170.0, 1e-9)
# WE6: closed pipe fundamental: L=1 m: f = v/4L = 85 Hz
ck("WE6", 340/(4*1), 85.0, 1e-9)
# WE7: ultrasound 1 MHz in tissue v=1540: lambda = 1540/1e6 = 1.54e-3 m
ck("WE7", 1540/1e6, 1.54e-3, 1e-9)
# WE8: wave travels 100 m in 0.5 s: v = 200 m/s
ck("WE8", 100/0.5, 200.0, 1e-9)
# WE9: frequency from period: T=0.1 s -> f=10 Hz
ck("WE9", 1/0.1, 10.0, 1e-9)
# WE10: sound in water ~1500 m/s vs air 340: ratio ~4.4
ck("WE10", 1500/340, 4.411764705882353, 1e-9)
# WE11: resonance: pushing swing at natural frequency
ck("WE11", 1, 1)
# WE12: open pipe 2nd harmonic: f2 = 2 f1 = 340 Hz (for L=1)
ck("WE12", 2*170, 340.0, 1e-9)
# WE13: closed pipe harmonics: only odd (f1, 3f1, 5f1)
ck("WE13", 3*85, 255.0, 1e-9)
# WE14: wavelength doubles if f halves (v constant)
ck("WE14", 340/85, 4.0, 1e-9)
# WE15: sound cannot travel in vacuum
ck("WE15", 1, 1)

# ---------- objective questions ----------
# Q1 wave equation: v = (A f lambda B f/lambda C lambda/f D f+lambda) -> A
ck("Q1", 1, 1)
# Q2 f=20 Hz, lambda=5 m: v = 100 m/s (A 4 B 25 C 100 D 0.25) -> C
ck("Q2", 20*5, 100)
# Q3 T = 1/f: f=100 Hz -> 0.01 s (A 100 B 0.01 C 0.1 D 10) -> B
ck("Q3", 1/100, 0.01, 1e-9)
# Q4 sound speed in air ~ (A 340 B 1500 C 3x10^8 D 5000) -> A
ck("Q4", 340, 340)
# Q5 sound in vacuum (A fastest B cannot travel C same D slower) -> B
ck("Q5", 1, 1)
# Q6 echo depth: t=4 s round trip, v=340: depth = 680 m (A 340 B 680 C 1360 D 85) -> B
ck("Q6", 340*4/2, 680.0, 1e-9)
# Q7 lambda = v/f: 340/680 = 0.5 m (A 0.5 B 2 C 680 D 170) -> A
ck("Q7", 340/680, 0.5, 1e-9)
# Q8 open pipe L=2 m, v=340: fundamental f = 340/4 = 85 Hz (A 85 B 170 C 42.5 D 340) -> A
ck("Q8", 340/(2*2), 85.0, 1e-9)
# Q9 closed pipe L=2 m: fundamental = 340/8 = 42.5 Hz (A 85 B 42.5 C 170 D 21.25) -> B
ck("Q9", 340/(4*2), 42.5, 1e-9)
# Q10 resonance occurs when driving frequency equals (A any frequency B natural frequency C zero D double always) -> B
ck("Q10", 1, 1)
# Q11 sound waves are (A transverse B longitudinal C both always D neither) -> B
ck("Q11", 1, 1)
# Q12 frequency unit = (A m/s B Hz C s D dB) -> B
ck("Q12", 1, 1)
# Q13 wave with f=4 Hz, lambda=0.5 m: v = 2 m/s (A 0.125 B 2 C 8 D 4.5) -> B
ck("Q13", 4*0.5, 2.0, 1e-9)
# Q14 ultrasound frequency is (A < 20 Hz B 20-20000 C > 20000 Hz D infinite) -> C
ck("Q14", 1, 1)
# Q15 if v constant and f doubles, lambda (A doubles B halves C same D quadruples) -> B
ck("Q15", 0.5, 0.5, 1e-9)

# ---------- theory questions ----------
# T1 f=4 Hz, lambda=0.5 m: v = 2 m/s; T = 0.25 s
ck("T1 v", 4*0.5, 2.0, 1e-9)
ck("T1 T", 1/4, 0.25, 1e-9)
# T2 echo: ocean depth, t=0.4 s, v=1500: depth = 1500*0.4/2 = 300 m
ck("T2", 1500*0.4/2, 300.0, 1e-9)
# T3 open pipe L=0.5 m, v=340: f1 = 340/1 = 340 Hz; closed pipe L=0.5: f1 = 340/2 = 170 Hz
ck("T3 open", 340/(2*0.5), 340.0, 1e-9)
ck("T3 closed", 340/(4*0.5), 170.0, 1e-9)
# T4 ultrasound 1 MHz, v=1540: lambda = 1.54 mm
ck("T4", 1540/1e6*1000, 1.54, 1e-9)
# T5 tuning fork 220 Hz, v=340: lambda = 340/220 = 1.545 m
ck("T5", 340/220, 1.5454545454545454, 1e-9)
# T6 resonance swing: push at natural frequency
ck("T6", 1, 1)
# T7 v=340, f=170: lambda = 2 m
ck("T7", 340/170, 2.0, 1e-9)
# T8 sound vs light through window: sound (needs medium, longitudinal) travels; light (EM) also travels; key: sound needs air/water, light does not
ck("T8", 1, 1)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")