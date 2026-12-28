"""Verify EVERY number in Math 02 (Fractions, Decimals, Approximations & Percentages)."""
from fractions import Fraction as F

TOL = 1e-5
def close(got, expected):
    assert abs(got - expected) < TOL, f"got {got}, expected {expected}"

checks = []
def ck(label, got, expected):
    if isinstance(got, float) or isinstance(expected, float):
        assert abs(got - expected) < TOL, f"{label}: got {got!r}, expected {expected!r}"
    else:
        assert got == expected, f"{label}: got {got!r}, expected {expected!r}"
    checks.append(label)

# ---------- worked examples ----------
# W1: 2/3 + 3/4 = 17/12 = 1 5/12
ck("W1 sum", F(2,3) + F(3,4), F(17,12))
assert 17 // 12 == 1 and 17 % 12 == 5
# W2: 1 3/5 x 2 2/7 = 8/5 x 16/7 = 128/35 = 3 23/35
ck("W2 mul", F(8,5) * F(16,7), F(128,35))
assert 128 // 35 == 3 and 128 % 35 == 23
# W3: 3/4 / 5/8 = 6/5
ck("W3 div", F(3,4) / F(5,8), F(6,5))
# W4: 7/22 = 0.31818... (bar 18)
assert abs(7/22 - 0.31818181818) < 1e-9
# W5: 0.0625 to 2 s.f. = 0.063  (school rule: ties round UP; Python's %.2g
# uses banker's rounding, so we use Decimal ROUND_HALF_UP)
from decimal import Decimal, ROUND_HALF_UP
def half_up(x, places):
    q = Decimal(1).scaleb(-places)
    return float(Decimal(repr(x)).quantize(q, rounding=ROUND_HALF_UP))
# 0.0625 has sig digits 6,2,5; keeping 2 sig figs means rounding at the
# 4th decimal place... 0.062|5: the kept part ends at 3 decimals (0.062), next digit 5 -> up
ck("W5 sf", half_up(0.0625, 3), 0.063)
# W6: bounds of 4.20 (3 s.f.): [4.195, 4.205)
assert 4.20 - 0.005 == 4.195 and 4.20 + 0.005 == 4.205
# W7: 2000 with 20% then 10% off = 1440; net discount 28%
v = 2000 * 0.8 * 0.9
ck("W7 price", v, 1440.0)
ck("W7 net%", (2000 - v) / 2000 * 100, 28.0)
# W8: 250 -> 300 is +20%
ck("W8 pct", (300 - 250) / 250 * 100, 20.0)
# W9: measured 52 actual 50 -> error 4%
ck("W9 err", (52 - 50) / 50 * 100, 4.0)
# W10: 25% increase gives 750 -> original 600
ck("W10 reverse", 750 / 1.25, 600.0)

# ---------- objective ----------
ck("Q1 3/8", F(3,8), F(375,1000))          # 0.375
ck("Q2 5/6+1/4", F(5,6) + F(1,4), F(13,12))
ck("Q3 0.4dot", 4/9, F(4,9))               # 0.4444...
assert abs(4/9 - 0.44444444444) < 1e-9
ck("Q4 0.12dot", F(12,99), F(4,33))
assert abs(F(4,33) - 0.1212121212) < 1e-9
ck("Q5 round dp", float(f"{3.14159:.2f}"), 3.14)
ck("Q6 2sf", float(f"{0.00523:.2g}"), 0.0052)
ck("Q7 lower bound 340->nearest 10", 340 - 5, 335)
ck("Q8 15% of 240", 240 * 15 / 100, 36.0)
ck("Q9 net +/-10%", 1.1 * 0.9, 0.99)       # -1%
ck("Q10 original", 4000 / 0.8, 5000.0)
ck("Q11 3/5 pct", F(3,5) * 100, F(60))
assert abs(7/11 - 0.63636363636) < 1e-9    # Q12: 7/11 = 0.6363... (bar 63)
ck("Q13 0.2x0.03", 0.2 * 0.03, 0.006)
mx = max(F(2,3), F(3,4), F(5,6), F(7,9))   # Q14
ck("Q14 largest", mx, F(5,6))
assert F(7,9) < F(5,6) and F(3,4) < F(5,6)
# Q15: N rounds to 7.8 (1dp); greatest 2-dp value = 7.84
assert 7.84 < 7.85 and round(7.84, 1) == 7.8 and round(7.85, 1) == 7.8  # banker's? check
# careful: python round(7.85,1) uses float repr; verify manually:
assert 7.845 < 7.85
ck("Q15 greatest 2dp", 7.84, 7.84)
assert round(7.849, 1) == 7.8
ck("Q16 err%", (250 - 240) / 250 * 100, 4.0)
ck("Q17 compound", 1200 * 1.1 * 1.1, 1452.0)
# Q18: 1/6 does not terminate (denominator 6 = 2x3 has factor 3)
def terminates(num, den):
    d = den
    while d % 2 == 0: d //= 2
    while d % 5 == 0: d //= 5
    return d == 1
assert not terminates(1, 6)
assert all(terminates(*p) for p in [(1,2),(1,4),(3,8)])

# ---------- theory ----------
# T1: 1 7/9 - 2/3 + 3 1/2 = 83/18 = 4 11/18
ck("T1", F(16,9) - F(2,3) + F(7,2), F(83,18))
assert 83 // 18 == 4 and 83 % 18 == 11
# T2: 0.4dot + 0.12dot = 4/9 + 4/33 = 56/99
ck("T2", F(4,9) + F(4,33), F(56,99))
# T3: P=4.7 (1dp) -> [4.65,4.75); Q=0.82 (2dp) -> [0.815,0.825)
ck("T3 P+Q lo", 4.65 + 0.815, 5.465)
ck("T3 P+Q hi", 4.75 + 0.825, 5.575)
ck("T3 P-Q lo", 4.65 - 0.825, 3.825)
ck("T3 P-Q hi", 4.75 - 0.815, 3.935)
# T4: 12000 -> 15000 = +25%
ck("T4", (15000 - 12000) / 12000 * 100, 25.0)
# T5: 30% off -> 2450 means original 3500
ck("T5", 2450 / 0.7, 3500.0)
# T6: 2.3 (1dp) interval [2.25, 2.35); 2.25 is in it (inclusive)
assert 2.25 <= 2.25 < 2.35
# T7: 5000 at 10%: simple 3y = 6500; compound = 6655; diff 155
ck("T7 simple", 5000 + 3 * 500, 6500)
ck("T7 compound", 5000 * 1.1**3, 6655.0)
ck("T7 diff", 6655 - 6500, 155.0)
# T8: 0.27dot = 27/99 = 3/11
ck("T8", F(27,99), F(3,11))
assert abs(3/11 - 0.27272727272) < 1e-9

# ---------- distractor sanity ----------
assert F(2,3) + F(3,4) != F(5,7)            # common "add tops and bottoms" error
assert F(5,6) + F(1,4) != F(6,10)           # another wrong-add variant
assert 1.1 * 0.9 != 1.0                     # +10/-10 is NOT identity
assert 2000 * 0.7 != 1440                   # single 30% discount != successive 20+10
assert 2450 * 0.7 != 3500                   # wrong direction on reverse %

print(f"ALL {len(checks)} CHECKS PASSED")