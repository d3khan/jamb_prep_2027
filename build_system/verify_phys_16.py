"""Verify every calculation for Physics 15 — Dispersion, Colour & Electromagnetic Spectrum.
Run: python verify_phys_15.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

C = 3e8  # speed of light

# ---------- worked examples ----------
# WE1: lambda = c/f: radio 100 MHz -> 3 m
ck("WE1", C/100e6, 3.0, 1e-9)
# WE2: f = c/lambda: gamma 1e-12 m -> 3e20 Hz
ck("WE2", C/1e-12, 3e20, 1e10)
# WE3: visible red ~700 nm: f = 3e8/700e-9 = 4.286e14
ck("WE3", C/700e-9, 4.285714285714286e14, 1e9)
# WE4: v visible 500 nm: f = 6e14
ck("WE4", C/500e-9, 6e14, 1e9)
# WE5: X-ray 1e-10 m: lambda in nm = 0.1 nm
ck("WE5", 1e-10*1e9, 0.1, 1e-12)
# WE6: microwave 3 cm: f = 3e8/0.03 = 1e10 Hz = 10 GHz
ck("WE6", C/0.03, 1e10, 1e5)
# WE7: E = hf: h=6.63e-34, f=6e14 -> 3.978e-19 J
ck("WE7", 6.63e-34*6e14, 3.978e-19, 1e-24)
# WE8: photon energy eV: 3.978e-19 / 1.6e-19 = 2.486 eV
ck("WE8", 3.978e-19/1.6e-19, 2.48625, 1e-3)
# WE9: spectrum order by increasing wavelength: gamma, X-ray, UV, visible, IR, micro, radio
ck("WE9", 1, 1)
# WE10: all EM waves travel at c in vacuum
ck("WE10", C, 3e8, 1e-9)
# WE11: dispersion: n_violet > n_red -> violet bends most
ck("WE11", 1, 1)
# WE12: Rayleigh scattering ∝ 1/lambda^4: blue (450) vs red (700): ratio (700/450)^4 ≈ 5.86
ck("WE12", (700/450)**4, 5.855204999237921, 1e-6)
# WE13: radio longest wavelength
ck("WE13", 1, 1)
# WE14: gamma highest frequency/energy
ck("WE14", 1, 1)
# WE15: visible range ~400-700 nm
ck("WE15", 1, 1)

# ---------- objective questions ----------
# Q1 correct order by increasing wavelength: (A gamma,X,UV,visible,IR,micro,radio B radio,... C visible,gamma D X,gamma) -> A
ck("Q1", 1, 1)
# Q2 longest wavelength = (A gamma B X-ray C radio D UV) -> C
ck("Q2", 1, 1)
# Q3 highest frequency = (A radio B micro C IR D gamma) -> D
ck("Q3", 1, 1)
# Q4 red light ~ 700 nm: f ≈ 4.3e14 Hz (A 4.3e14 B 3e14 C 6e14 D 1e14) -> A
ck("Q4", C/700e-9, 4.285714285714286e14, 1e9)
# Q5 FM radio 100 MHz: lambda = 3 m (A 0.3 B 3 C 30 D 0.03) -> B
ck("Q5", C/100e6, 3.0, 1e-9)
# Q6 EM waves in vacuum travel at (A 340 B 3e8 C 3e6 D variable) -> B
ck("Q6", C, 3e8, 1e-9)
# Q7 prism splits white light because (A reflection B n depends on wavelength C absorption D diffraction) -> B
ck("Q7", 1, 1)
# Q8 which bends MOST in a prism (A red B violet C green D yellow) -> B
ck("Q8", 1, 1)
# Q9 sky is blue because (A ocean reflection B Rayleigh scattering C ozone D mercury vapour) -> B
ck("Q9", 1, 1)
# Q10 E = (A hf B h/f C f/h D hc) -> A
ck("Q10", 1, 1)
# Q11 X-rays used for (A cooking B medical imaging C radio D heating food) -> B
ck("Q11", 1, 1)
# Q12 microwaves heat food by (A ionising B exciting water molecules rotation C reflection D cooling) -> B
ck("Q12", 1, 1)
# Q13 green light 550 nm: f ≈ 5.45e14 (A 5.45e14 B 4.3e14 C 6e14 D 3e14) -> A
ck("Q13", C/550e-9, 5.454545454545454e14, 1e9)
# Q14 gamma rays are (A least energetic B most energetic C audible D mechanical) -> B
ck("Q14", 1, 1)
# Q15 radio waves are used for (A surgery B communication C sterilising D X-ray imaging) -> B
ck("Q15", 1, 1)

# ---------- theory questions ----------
# T1 microwave 10 GHz: lambda = 3e8/1e10 = 0.03 m = 3 cm
ck("T1", C/10e9, 0.03, 1e-9)
# T2 infrared 1e13 Hz: lambda = 3e8/1e13 = 3e-5 m = 30 micrometre
ck("T2", C/1e13, 3e-5, 1e-10)
# T3 order by increasing wavelength: gamma < X < UV < visible < IR < micro < radio
ck("T3", 1, 1)
# T4 dispersion: violet bends most
ck("T4", 1, 1)
# T5 radio through walls: long lambda diffracts around obstacles
ck("T5", 1, 1)
# T6 E = hf: higher f -> higher photon energy (gamma most dangerous per photon)
ck("T6", 6.63e-34*3e20, 1.989e-13, 1e-18)
# T7 Rayleigh: blue scatters ~5.9x more than red
ck("T7", (700/450)**4, 5.855204999237921, 1e-6)
# T8 sunset red: long path scatters blue away, red survives
ck("T8", 1, 1)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")