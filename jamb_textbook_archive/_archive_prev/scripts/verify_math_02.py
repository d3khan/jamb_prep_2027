"""Verify every calculation for MATH 02: Fractions, Decimals, Approximations & Percentages."""
from fractions import Fraction as F

def check(label, got, expected):
    if isinstance(got, float) and isinstance(expected, (int, float)):
        ok = abs(got - expected) < 1e-5
    else:
        ok = got == expected
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {label}: got={got!r} expected={expected!r}")
    assert ok, label

# ---------- fractions ----------
check("2/3 + 3/4", F(2, 3) + F(3, 4), F(17, 12))
check("5 1/2 - 2 1/3", F(11, 2) - F(7, 3), F(19, 6))
check("2 1/4 + 1 2/3 - 3/4", F(9, 4) + F(5, 3) - F(3, 4), F(19, 6))
check("WE2: 2 1/2 / (1 1/3) * 3/5", F(5, 2) / F(4, 3) * F(3, 5), F(9, 8))
check("WE3: (3/4 of 8/9) / 2 2/3", (F(3, 4) * F(8, 9)) / F(8, 3), F(1, 4))
check("7/10 - 1/4 + 2/5", F(7, 10) - F(1, 4) + F(2, 5), F(17, 20))
check("mixed 3 2/5 x 1 1/4", F(17, 5) * F(5, 4), F(17, 4))
# 19/6 as mixed: 3 1/6 ; 17/4 = 4 1/4 ; 9/8 = 1 1/8
check("19/6 mixed int part", 19 // 6, 3); check("19/6 rem", 19 % 6, 1)

# ---------- recurring decimals ----------
def rep_to_frac(int_part, rep):  # int_part.rep...
    r = len(rep)
    return F(int(int_part + rep) - int(int_part)) / (10 ** r - 1) if int(int_part) else F(int(rep)) / (10 ** r - 1)
check("0.(4) = 4/9", F(4, 9), F(4, 9)); assert float(F(4, 9)) == 0.4444444444444444
check("0.(12) = 4/33", F(12, 99), F(4, 33))
check("0.2(3) = 7/30 via (23-2)/90", F(23 - 2, 90), F(7, 30))
check("0.(45) = 5/11", F(45, 99), F(5, 11))
# 1.2(6) = 1.2666... = (126-12)/90 = 114/90 = 19/15
check("1.2(6) = 19/15", F(126 - 12, 90), F(19, 15))
check("0.375 = 3/8", F(375, 1000), F(3, 8))
check("0.0625 = 1/16", F(625, 10000), F(1, 16))

# ---------- approximations ----------
import decimal
from decimal import Decimal, ROUND_HALF_UP
def sig_round(x, n):
    d = Decimal(str(x))
    if d == 0: return d
    exp = d.adjusted() - (n - 1)
    q = Decimal(1).scaleb(exp)
    return d.quantize(q, rounding=ROUND_HALF_UP)
check("0.04562 -> 2 s.f.", str(sig_round(0.04562, 2)), "0.046")
check("0.04562 -> 3 s.f.", str(sig_round(0.04562, 3)), "0.0456")
check("12345 -> 3 s.f.", str(sig_round(12345, 3)), "1.23E+4")
check("2.5 -> 0 dp (half up)", str(Decimal("2.5").quantize(Decimal("1"), rounding=ROUND_HALF_UP)), "3")
check("0.84562 -> 2 dp", str(Decimal("0.84562").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)), "0.85")

# bounds: L = 8.5 cm (1 dp), W = 4.5 cm (1 dp)
LB_L, UB_L = Decimal("8.45"), Decimal("8.55")
LB_W, UB_W = Decimal("4.45"), Decimal("4.55")
ub_area = UB_L * UB_W; lb_area = LB_L * LB_W
check("UB area 8.55*4.55", str(ub_area), "38.9025")
check("LB area 8.45*4.45", str(lb_area), "37.6025")
check("nominal area", str(Decimal("8.5") * Decimal("4.5")), "38.25")
# perimeter bounds
ub_p = 2 * (UB_L + UB_W); lb_p = 2 * (LB_L + LB_W)
check("UB perimeter", str(ub_p), "26.20"); check("LB perimeter", str(lb_p), "25.80")

# ---------- percentages ----------
check("15% of 240", 240 * 15 / 100, 36)
check("20% increase then 10% decrease net %", round((1.2 * 0.9 - 1) * 100, 9), 8.0)
check("net factor 1.08", round(1.2 * 0.9, 4), 1.08)
check("CI 1200 @10% 2y", round(1200 * 1.1 ** 2, 6), 1452.0)
check("SI 5000 @8% 3y interest", 5000 * 8 * 3 / 100, 1200.0)
check("total amount", 5000 + 1200, 6200)
check("60 as % of 75", 60 / 75 * 100, 80.0)
check("price up 25%: 400 -> ", 400 * 1.25, 500.0)
check("discount 15% on 2400", 2400 * 0.85, 2040.0)
# successive discount 20% then 10% on 5000
check("successive discount 5000", 5000 * 0.8 * 0.9, 3600.0)
check("single-equiv discount %", (1 - 0.8 * 0.9) * 100, 28.0)
# error: measured 40 vs actual 38 -> %error
check("% error 40 vs 38", round((40 - 38) / 38 * 100, 2), 5.26)

print("\nAll MATH-02 verifications passed.")