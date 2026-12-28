"""Verify every calculation for Math 03 — Indices, Logarithms & Surds.
Run: python verify_math_03.py   (must print ALL PASS)
"""
import sys, math

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: 2^3 x 2^4 = 2^7 = 128
ck("WE1", 2**3 * 2**4, 128)
# WE2: 3^5 / 3^2 = 3^3 = 27
ck("WE2", 3**5 / 3**2, 27.0, 1e-9)
# WE3: (2^3)^2 = 2^6 = 64
ck("WE3", (2**3)**2, 64)
# WE4: 5^0 = 1
ck("WE4", 5**0, 1)
# WE5: 2^-3 = 1/8
ck("WE5", 2**-3, 0.125, 1e-9)
# WE6: 8^(1/3) = 2 ; 16^(1/4) = 2 ; 27^(2/3) = 9
ck("WE6a", 8**(1/3), 2.0, 1e-9)
ck("WE6b", 16**(1/4), 2.0, 1e-9)
ck("WE6c", 27**(2/3), 9.0, 1e-9)
# WE7: 4^(3/2) = 8
ck("WE7", 4**1.5, 8.0, 1e-9)
# WE8: log10(1000) = 3 ; log2(32) = 5 ; log10(0.01) = -2
ck("WE8a", math.log10(1000), 3.0, 1e-9)
ck("WE8b", math.log2(32), 5.0, 1e-9)
ck("WE8c", math.log10(0.01), -2.0, 1e-9)
# WE9: log(a) + log(b) = log(ab): log10(2)+log10(5) = 1
ck("WE9", math.log10(2) + math.log10(5), 1.0, 1e-9)
# WE10: log10(8) = 3 log10(2); with log10 2 = 0.3010 -> 0.9030
ck("WE10", 3 * 0.3010, 0.9030, 1e-9)
ck("WE10b", math.log10(8), 0.9030899869919435, 1e-5)
# WE11: sqrt(50) = 5 sqrt(2); 5*sqrt2 = 7.0710678...
ck("WE11", 5 * math.sqrt(2), 7.0710678118654755, 1e-9)
# WE12: sqrt(12) + sqrt(27) = 2 sqrt3 + 3 sqrt3 = 5 sqrt3 = 8.660254...
ck("WE12", math.sqrt(12) + math.sqrt(27), 5 * math.sqrt(3), 1e-9)
ck("WE12b", 5 * math.sqrt(3), 8.660254037844386, 1e-9)
# WE13: rationalise 1/sqrt(5) = sqrt(5)/5 = 0.4472135955
ck("WE13", 1 / math.sqrt(5), math.sqrt(5) / 5, 1e-9)
ck("WE13b", math.sqrt(5) / 5, 0.4472135954999579, 1e-9)
# WE14: 3^x = 81 -> x = 4
ck("WE14", 3**4, 81)
# WE15: 2^(x+1) = 32 -> x = 4
ck("WE15", 2**(4 + 1), 32)

# ---------- objective questions ----------
# Q1 simplify a^3 x a^4 = a^7 (A a^7 B a^12 C a^1 D 2a^7) -> A
ck("Q1 exponent", 3 + 4, 7)
# Q2 (x^2)^3 = x^6 (A x^5 B x^6 C x^8 D x^9) -> B
ck("Q2", 2 * 3, 6)
# Q3 5^-2 = 1/25 = 0.04 (A -25 B -10 C 0.04 D 25) -> C
ck("Q3", 5**-2, 0.04, 1e-9)
# Q4 64^(1/2) = 8 (A 4 B 8 C 16 D 32) -> B
ck("Q4", 64**0.5, 8.0, 1e-9)
# Q5 81^(3/4) = 27 (A 9 B 18 C 27 D 54) -> C  (81^(1/4)=3, 3^3=27)
ck("Q5", 81**0.75, 27.0, 1e-9)
# Q6 log10(10000) = 4 (A 2 B 3 C 4 D 5) -> C
ck("Q6", math.log10(10000), 4.0, 1e-9)
# Q7 log2(64) = 6 (A 5 B 6 C 7 D 8) -> B
ck("Q7", math.log2(64), 6.0, 1e-9)
# Q8 if log10(x) = 2 then x = 100 (A 10 B 20 C 100 D 1000) -> C
ck("Q8", 10**2, 100)
# Q9 log5 + log20 = log100 = 2 (A 2 B 25 C 10 D 5) -> A
ck("Q9", math.log10(5) + math.log10(20), 2.0, 1e-9)
# Q10 sqrt(72) simplified = 6 sqrt2 (A 2sqrt18 B 6sqrt2 C 8sqrt3 D 36sqrt2) -> B
ck("Q10", math.sqrt(72), 6 * math.sqrt(2), 1e-9)
ck("Q10b", 6 * math.sqrt(2), 8.48528137423857, 1e-9)
# Q11 sqrt(48) - sqrt(12) = 4sqrt3 - 2sqrt3 = 2sqrt3 = 3.4641 (A sqrt36=6 B 2sqrt3 C 3sqrt2 D 2sqrt6) -> B
ck("Q11", math.sqrt(48) - math.sqrt(12), 2 * math.sqrt(3), 1e-9)
ck("Q11b", 2 * math.sqrt(3), 3.4641016151377544, 1e-9)
# Q12 2^x = 1/32 -> x = -5 (A 5 B -5 C -6 D 25) -> B
ck("Q12", 2**-5, 1/32, 1e-9)
# Q13 (27/8)^(2/3) = (3^(2/3))^... = 9/4 = 2.25 (A 3/2 B 9/4 C 27/4 D 2) -> B
ck("Q13", (27/8)**(2/3), 2.25, 1e-9)
# Q14 log10(2) = 0.3010, log10(3) = 0.4771; log10(6) = 0.7781 (A 0.7781 B 0.1761 C 1.5843 D 0.6990) -> A
ck("Q14", math.log10(6), 0.7781512503836436, 1e-4)
ck("Q14b", 0.3010 + 0.4771, 0.7781, 1e-9)
# Q15 10^(log10(7)) = 7 (A 7 B 10 C log10(7) D 70) -> A  (identity a^(log_a x) = x)
ck("Q15", 10**math.log10(7), 7.0, 1e-9)

# ---------- theory questions ----------
# T1 solve 3^(2x-1) = 81: 2x-1 = 4 -> x = 2.5
ck("T1", 3**(2*2.5 - 1), 81.0, 1e-9)
# T2 solve 5^(x+2) - 5^x = 120: 5^x(25-1)=120 -> 5^x = 5 -> x = 1
ck("T2", 5**1 * 24, 120.0, 1e-9)
# T3 simplify (16 a^6 b^-4)^(1/2) = 4 a^3 / b^2
ck("T3a", 16**0.5, 4.0, 1e-9)
ck("T3b", 6 * 0.5, 3.0, 1e-9)
ck("T3c", -4 * 0.5, -2.0, 1e-9)
# T4 evaluate log2(1/8) + log2(32) = -3 + 5 = 2
ck("T4", math.log2(1/8) + math.log2(32), 2.0, 1e-9)
# T5 rationalise 6/sqrt(3) = 2 sqrt3 = 3.4641
ck("T5", 6 / math.sqrt(3), 2 * math.sqrt(3), 1e-9)
# T6 given log10 2 = 0.3010, find log10 5 = 1 - 0.3010 = 0.6990
ck("T6", 1 - 0.3010, 0.6990, 1e-9)
ck("T6b", math.log10(5), 0.6989700043360187, 1e-4)
# T7 simplify (sqrt(50) x sqrt(8)) / sqrt(2): sqrt400/sqrt2 = 20/sqrt2 = 10 sqrt2 = 14.1421
ck("T7", math.sqrt(50) * math.sqrt(8) / math.sqrt(2), 10 * math.sqrt(2), 1e-9)
ck("T7b", 10 * math.sqrt(2), 14.142135623730951, 1e-9)
# T8 solve 4^x - 2^x - 6 = 0 (multi-concept, substitution y=2^x): y^2 - y - 6 = 0 -> y=3 -> x = log2(3) = 1.58496
y = 3
ck("T8a quad", y*y - y - 6, 0)
ck("T8b", 2**1.584962500721156, 3.0, 1e-6)
ck("T8c", math.log2(3), 1.5849625007211563, 1e-9)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")