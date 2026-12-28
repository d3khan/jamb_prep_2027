"""Verify every calculation for Math 02 — Fractions, Decimals, Approximations & Percentages.
Run: python verify_math_02.py   (must print ALL PASS)
"""
import sys
from fractions import Fraction as F

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: 3/4 + 5/6 = 19/12
ck("WE1", F(3,4) + F(5,6), F(19,12))
# WE2: 1 1/2 x 1 3/5 = 3/2 * 8/5 = 24/10 = 12/5 = 2 2/5
ck("WE2", F(3,2) * F(8,5), F(12,5))
# WE3: 0.75 as fraction = 3/4
ck("WE3", F(75,100), F(3,4))
# WE4: 7/8 as decimal = 0.875
ck("WE4", float(F(7,8)), 0.875, 1e-9)
# WE5: recurring 0.(3) = 1/3 ; 0.(6) = 2/3
ck("WE5a", F(3,9), F(1,3))
ck("WE5b", F(6,9), F(2,3))
# WE5c: 0.(27) = 27/99 = 3/11
ck("WE5c", F(27,99), F(3,11))
# WE6: 25% of 480 = 120
ck("WE6", 480 * 25 / 100, 120.0, 1e-9)
# WE7: 45 is what % of 60 = 75%
ck("WE7", 45 / 60 * 100, 75.0, 1e-9)
# WE8: increase 200 by 15% = 230
ck("WE8", 200 * 1.15, 230.0, 1e-9)
# WE9: successive discounts 20% then 10% on 500 = 500*0.8*0.9 = 360
ck("WE9", 500 * 0.8 * 0.9, 360.0, 1e-9)
# WE10: error/percentage error: measured 45 vs true 40 -> %error = 12.5%
ck("WE10", abs(45 - 40) / 40 * 100, 12.5, 1e-9)
# WE11: round 3.14159 to 2 dp = 3.14 ; to 1 sf... 3.14159 to 3 s.f. = 3.14
ck("WE11a", round(3.14159, 2), 3.14, 1e-9)
ck("WE11b", float(f"{3.14159:.2g}"), 3.1, 1e-9)
# WE12: 0.00456 to 2 significant figures = 0.0046
ck("WE12", float(f"{0.00456:.2g}"), 0.0046, 1e-12)
# WE13: upper/lower bounds: 40 to 1 s.f. -> bounds [35, 45)
ck("WE13 lower", 40 - 5, 35)
ck("WE13 upper", 40 + 5, 45)

# ---------- objective questions ----------
# Q1 2/3 + 3/4 = 17/12 (A 5/7 B 17/12 C 11/12 D 1 5/12) -> B
ck("Q1", F(2,3) + F(3,4), F(17,12))
# Q2 1 1/4 of 3 1/3 = 5/4 * 10/3 = 25/6 = 4 1/6 (A 4 1/6 B 3 3/4 C 4 1/3 D 5 1/6) -> A
ck("Q2", F(5,4) * F(10,3), F(25,6))
ck("Q2 mixed", F(25,6) - 4, F(1,6))
# Q3 0.6 as a fraction in lowest terms = 3/5 (A 6/10 B 3/5 C 2/3 D 5/6) -> B (note A equivalent but not lowest)
ck("Q3", F(6,10), F(3,5))
# Q4 5/16 as a decimal = 0.3125 (A 0.3125 B 0.516 C 0.165 D 3.2) -> A
ck("Q4", float(F(5,16)), 0.3125, 1e-9)
# Q5 0.(45) as a fraction = 45/99 = 5/11 (A 9/20 B 5/11 C 45/100 D 4/9) -> B
ck("Q5", F(45,99), F(5,11))
# Q6 15% of 240 = 36 (A 30 B 36 C 40 D 45) -> B
ck("Q6", 240 * 15 / 100, 36.0, 1e-9)
# Q7 express 7 as a percentage of 28 = 25% (A 4% B 21% C 25% D 400%) -> C
ck("Q7", 7 / 28 * 100, 25.0, 1e-9)
# Q8 a shirt costing 2500 is discounted 12%; new price = 2200 (A 2156 B 2200 C 2300 D 2312) -> B
ck("Q8", 2500 * 0.88, 2200.0, 1e-9)
# Q9 price increases 10% then decreases 10%: net factor 0.99 -> 1% loss (A gain 1% B loss 1% C no change D loss 2%) -> B
ck("Q9", 1.1 * 0.9, 0.99, 1e-9)
# Q10 0.3025 to 2 decimal places = 3025/10000... to 2dp = 0.30 (A 0.3 B 0.30 C 0.303 D 30.25) -> B (0.30 shows 2dp)
ck("Q10", float(f"{0.3025:.2f}"), 0.30, 1e-9)
# Q11 12.3456 corrected to 3 significant figures = 12.3 (A 12.3 B 12.35 C 12.346 D 12) -> A
ck("Q11", float(f"{12.3456:.3g}"), 12.3, 1e-9)
# Q12 a length measured as 50 cm correct to nearest cm: bounds 49.5 to 50.5 (A 49-51 B 49.5-50.5 C 45-55 D 50-50) -> B
ck("Q12", 50 - 0.5, 49.5, 1e-9)
# Q13 3/8 + 1/4 = 5/8 (A 4/12 B 5/8 C 1/2 D 3/8) -> B  (multi-concept: unlike denominators)
ck("Q13", F(3,8) + F(1,4), F(5,8))
# Q14 2.5% of 2000 = 50 (A 5 B 50 C 500 D 25) -> B
ck("Q14", 2000 * 2.5 / 100, 50.0, 1e-9)
# Q15 which is largest: 2/3, 3/4, 5/8, 7/12 -> 3/4 (A 2/3 B 3/4 C 5/8 D 7/12) -> B
vals = {"2/3": F(2,3), "3/4": F(3,4), "5/8": F(5,8), "7/12": F(7,12)}
ck("Q15 largest", max(vals, key=vals.get), "3/4")

# ---------- theory questions ----------
# T1 simplify (2 2/5 - 1 1/2) / 3/5 : 12/5 - 3/2 = 24/10-15/10 = 9/10; (9/10)/(3/5) = 9/10*5/3 = 3/2
ck("T1", (F(12,5) - F(3,2)) / F(3,5), F(3,2))
# T2 0.(18) as fraction = 18/99 = 2/11
ck("T2", F(18,99), F(2,11))
# T3 a population of 12000 grows 5% then falls 5%: 12000*1.05*0.95 = 11970
ck("T3", 12000 * 1.05 * 0.95, 11970.0, 1e-9)
# T4 express 5/6 as a percentage to 1 dp = 83.3%
ck("T4", float(f"{F(5,6)*100:.1f}"), 83.3, 1e-9)
# T5 a car travels 156 km correct to 3 s.f.; find lower bound of speed if time = 2.0 h -> 155.5/2 = 77.75
ck("T5", 155.5 / 2.0, 77.75, 1e-9)
# T6 3/7 + 5/14 - 1/2 = 6/14+5/14-7/14 = 4/14 = 2/7 (multi-concept)
ck("T6", F(3,7) + F(5,14) - F(1,2), F(2,7))
# T7 mark 68 out of 85 as percentage = 80%
ck("T7", 68 / 85 * 100, 80.0, 1e-9)
# T8 round 0.06348 to 2 significant figures = 0.063 ; cross-topic to Physics measurements
ck("T8", float(f"{0.06348:.2g}"), 0.063, 1e-12)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")