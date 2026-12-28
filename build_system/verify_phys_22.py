"""Verify every calculation for Physics 22 — Atomic Models, Photoelectric Effect,
X-Rays & Radioactivity. Run: python verify_phys_22.py  (must print ALL PASS)

Constants: h = 6.63e-34 J.s; c = 3.0e8 m/s; e = 1.6e-19 C; 1 eV = 1.6e-19 J.
Hydrogen levels: E_n = -13.6/n^2 eV.
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

H = 6.63e-34; C = 3.0e8; E_CH = 1.6e-19

checks = []
def ck(name, got, expected, tol=1e-9):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: photon E = hf, f = 5.0e14 Hz
ck("WE1 J", H*5.0e14, 3.315e-19, 1e-24)
ck("WE1 eV", H*5.0e14/E_CH, 2.071875, 1e-9)
# WE2: photoelectric KEmax = hf - phi, f=1.0e15, phi=3.0e-19 J
ck("WE2 J", H*1.0e15 - 3.0e-19, 3.63e-19, 1e-24)
ck("WE2 eV", (H*1.0e15 - 3.0e-19)/E_CH, 2.26875, 1e-9)
# WE3: threshold frequency f0 = phi/h, phi = 3.0e-19 J
ck("WE3", 3.0e-19/H, 4.5248868778280544e14, 1e6)
# WE4: hydrogen transition n=4 -> n=2 photon energy = E4 - E2
ck("WE4", (-13.6/16) - (-13.6/4), 2.55, 1e-9)
# WE5: half-life N = N0*(1/2)^(t/t_half), N0=800 mg, t_half=5 y, t=20 y
ck("WE5", 800*(0.5)**(20/5), 50.0, 1e-9)
# WE6: fraction remaining after 3 half-lives
ck("WE6", (0.5)**3, 0.125, 1e-9)
# WE7: wavelength lambda = c/f, f = 5.0e14 Hz  (in nm)
ck("WE7 nm", C/5.0e14*1e9, 600.0, 1e-6)
# WE8: stopping potential Vs = KEmax/e, KEmax = 3.63e-19 J
ck("WE8", (H*1.0e15 - 3.0e-19)/E_CH, 2.26875, 1e-9)

# ---------- objective questions ----------
# Q1 nuclear model = Rutherford (conceptual)
ck("Q1", 1, 1)
# Q2 isotopes: same protons, different neutrons (conceptual)
ck("Q2", 1, 1)
# Q3 Planck constant unit = J.s (conceptual)
ck("Q3", 1, 1)
# Q4 E = hf, f=6.0e14 -> 3.978e-19 J (A 6.63e-19 B 3.978e-19 C 1.10e-19 D 2.49e-19) -> B
ck("Q4", H*6.0e14, 3.978e-19, 1e-24)
# Q5 KEmax = hf - phi, f=1.0e15, phi=2.0e-19 -> 4.63e-19 J (A 8.63 B 6.63 C 4.63 D 2.0 e-19) -> C
ck("Q5", H*1.0e15 - 2.0e-19, 4.63e-19, 1e-24)
# Q6 threshold frequency f0 = phi/h (conceptual)
ck("Q6", 1, 1)
# Q7 intensity doubled (f>f0): KEmax unchanged, number doubles (conceptual)
ck("Q7", 1, 1)
# Q8 E3 = -13.6/9 = -1.51 eV (A -3.4 B -0.85 C -1.51 D -13.6) -> C
ck("Q8", -13.6/9, -1.511111111111111, 1e-9)
# Q9 emission line spectrum: electrons fall to lower levels (conceptual)
ck("Q9", 1, 1)
# Q10 half-life N0=400 g, t_half=3 d, t=9 d -> 50 g (A 200 B 100 C 50 D 25) -> C
ck("Q10", 400*(0.5)**(9/3), 50.0, 1e-9)
# Q11 alpha particle = helium nucleus (conceptual)
ck("Q11", 1, 1)
# Q12 most penetrating = gamma (conceptual)
ck("Q12", 1, 1)
# Q13 most ionising = alpha (conceptual)
ck("Q13", 1, 1)
# Q14 X-rays: fast electrons decelerated at a metal target (conceptual)
ck("Q14", 1, 1)
# Q15 half-life depends on the isotope, not T/P/chemistry (conceptual)
ck("Q15", 1, 1)

# ---------- theory questions ----------
# T1: E = hf, f = 5.0e14
ck("T1", H*5.0e14, 3.315e-19, 1e-24)
# T2: KEmax = hf - phi, f=1.0e15, phi=3.0e-19
ck("T2", H*1.0e15 - 3.0e-19, 3.63e-19, 1e-24)
# T3: threshold frequency f0 = phi/h, phi=3.0e-19
ck("T3", 3.0e-19/H, 4.5248868778280544e14, 1e6)
# T4: photon emitted n=4 -> n=2 = 2.55 eV
ck("T4", (-13.6/16) - (-13.6/4), 2.55, 1e-9)
# T5: half-life N0=800 mg, t_half=5 y, t=20 y -> 50 mg
ck("T5", 800*(0.5)**(20/5), 50.0, 1e-9)
# T6: wavelength lambda = c/f, f=5.0e14 -> 600 nm
ck("T6", C/5.0e14*1e9, 600.0, 1e-6)
# T7: stopping potential Vs = KEmax/e, KEmax=3.63e-19 J
ck("T7", (H*1.0e15 - 3.0e-19)/E_CH, 2.26875, 1e-9)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")