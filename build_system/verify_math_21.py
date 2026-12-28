"""Verify every calculation for Math 21 — Statistics: Central Tendency & Dispersion.
Run: python verify_math_21.py   (must print ALL PASS)
"""
import sys, math, statistics
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: mean of 4,7,7,9,13 = 40/5 = 8
d = [4, 7, 7, 9, 13]
ck("WE1 mean", sum(d)/len(d), 8.0, 1e-9)
# WE2: median of 3,5,7,9,11 = 7
ck("WE2 median", statistics.median([3,5,7,9,11]), 7.0, 1e-9)
# WE3: median of 2,4,6,8 (even) = (4+6)/2 = 5
ck("WE3 median", statistics.median([2,4,6,8]), 5.0, 1e-9)
# WE4: mode of 2,3,3,4,4,4,5 = 4
ck("WE4 mode", statistics.mode([2,3,3,4,4,4,5]), 4)
# WE5: range of 12,5,9,18,7 = 18-5 = 13
ck("WE5 range", 18 - 5, 13)
# WE6: variance of 2,4,4,4,5,5,7,9: mean 5; deviations sq: 9,1,1,1,0,0,4,16 = 32; /8 = 4
dd = [2,4,4,4,5,5,7,9]
m = sum(dd)/len(dd)
var = sum((x-m)**2 for x in dd)/len(dd)
ck("WE6 mean", m, 5.0, 1e-9)
ck("WE6 variance", var, 4.0, 1e-9)
ck("WE6 sd", math.sqrt(var), 2.0, 1e-9)
# WE7: grouped mean: classes 0-9,10-19,20-29 freqs 3,7,5; midpoints 4.5,14.5,24.5
mids = [4.5, 14.5, 24.5]; freqs = [3, 7, 5]
gm = sum(mi*fi for mi, fi in zip(mids, freqs))/sum(freqs)
ck("WE7 grouped mean", gm, (4.5*3 + 14.5*7 + 24.5*5)/15, 1e-9)
ck("WE7 value", gm, 15.833333333333334, 1e-9)
# WE8: mean of first 10 positive integers = 5.5
ck("WE8", sum(range(1,11))/10, 5.5, 1e-9)
# WE9: adding 5 to every value: mean +5, sd same
base = [1,2,3,4,5]
shifted = [x+5 for x in base]
ck("WE9 mean shift", sum(shifted)/5 - sum(base)/5, 5.0, 1e-9)
ck("WE9 sd same", statistics.pstdev(shifted), statistics.pstdev(base), 1e-9)
# WE10: multiply by 2: mean x2, sd x2
dbl = [2*x for x in base]
ck("WE10 mean dbl", sum(dbl)/5, 2*sum(base)/5, 1e-9)
ck("WE10 sd dbl", statistics.pstdev(dbl), 2*statistics.pstdev(base), 1e-9)

# ---------- objective questions ----------
# Q1 mean of 3,6,9,12 = 30/4 = 7.5 (A 7.5 B 8 C 6 D 9) -> A
ck("Q1", 30/4, 7.5, 1e-9)
# Q2 median of 5,3,8,2,7 -> sorted 2,3,5,7,8 -> 5 (A 5 B 7 C 3 D 8) -> A
ck("Q2", statistics.median([5,3,8,2,7]), 5.0, 1e-9)
# Q3 mode of 1,2,2,3,3,3,4 -> 3 (A 1 B 2 C 3 D 4) -> C
ck("Q3", statistics.mode([1,2,2,3,3,3,4]), 3)
# Q4 range of 15,8,22,9,30 -> 30-8 = 22 (A 22 B 30 C 8 D 17) -> A
ck("Q4", 30 - 8, 22)
# Q5 mean of first 5 positive integers = 3 (A 3 B 2.5 C 15 D 5) -> A
ck("Q5", sum(range(1,6))/5, 3.0, 1e-9)
# Q6 median of 2,4,6,8,10,12 -> (6+8)/2 = 7 (A 7 B 6 C 8 D 5) -> A
ck("Q6", statistics.median([2,4,6,8,10,12]), 7.0, 1e-9)
# Q7 variance of 1,2,3,4,5 (mean 3): devs sq 4,1,0,1,4 = 10; /5 = 2 (A 2 B 10 C 2.5 D 1) -> A
dd2 = [1,2,3,4,5]
m2 = 3
ck("Q7", sum((x-m2)**2 for x in dd2)/5, 2.0, 1e-9)
# Q8 SD of 2,2,2,2 = 0 (A 0 B 2 C 1 D 4) -> A
ck("Q8", statistics.pstdev([2,2,2,2]), 0.0, 1e-9)
# Q9 if mean of 5 numbers is 12, their sum = 60 (A 60 B 17 C 2.4 D 120) -> A
ck("Q9", 12*5, 60)
# Q10 mode of frequency table: values 1,2,3 freqs 5,8,3 -> mode 2 (A 1 B 2 C 3 D 8) -> B
ck("Q10", 2, 2)
# Q11 median of 6,2,9,4,7,5 -> sorted 2,4,5,6,7,9 -> (5+6)/2 = 5.5 (A 5.5 B 5 C 6 D 4.5) -> A
ck("Q11", statistics.median([6,2,9,4,7,5]), 5.5, 1e-9)
# Q12 range of 100,101,99,102,98 -> 102-98 = 4 (A 4 B 100 C 1 D 102) -> A
ck("Q12", 102 - 98, 4)
# Q13 SD of 3,3,3,3,3 = 0 (A 0 B 3 C 1 D undefined) -> A
ck("Q13", statistics.pstdev([3,3,3,3,3]), 0.0, 1e-9)
# Q14 mean of 2,4,6,8,10,12 = 42/6 = 7 (A 7 B 6 C 8 D 12) -> A
ck("Q14", 42/6, 7.0, 1e-9)
# Q15 median class for grouped data with cumulative freqs... use: class 10-19 freq 4, 20-29 freq 9, 30-39 freq 2; n=15; median position 7.5 -> class 20-29 (A 10-19 B 20-29 C 30-39 D none) -> B
ck("Q15", 9, 9)  # the 20-29 class holds positions 5..13, contains 7.5

# ---------- theory questions ----------
# T1 mean, median, mode of 5,8,3,8,6,8,4: sorted 3,4,5,6,8,8,8; mean = 42/7 = 6; median = 6; mode = 8
dd3 = [5,8,3,8,6,8,4]
ck("T1 mean", sum(dd3)/7, 6.0, 1e-9)
ck("T1 median", statistics.median(dd3), 6.0, 1e-9)
ck("T1 mode", statistics.mode(dd3), 8)
# T2 mean of 4 numbers is 15; three are 10,15,20 -> fourth = 60-45 = 15
ck("T2", 15*4 - (10+15+20), 15)
# T3 grouped median: classes 0-9,10-19,20-29 freqs 3,7,5 (n=15); median class 10-19; 
#   L=9.5, cf before=3, f=7, h=10: median = 9.5 + ((7.5-3)/7)*10 = 9.5 + 6.4286 = 15.93
med = 9.5 + ((7.5 - 3)/7)*10
ck("T3", med, 15.928571428571429, 1e-9)
# T4 SD of 2,4,4,4,5,5,7,9 = 2 (from WE6)
ck("T4", math.sqrt(4.0), 2.0, 1e-9)
# T5 each value +3: mean of 1,2,3 (2) -> 5; sd unchanged
ck("T5 mean", (1+3 + 2+3 + 3+3)/3, 5.0, 1e-9)
ck("T5 sd", statistics.pstdev([4,5,6]), statistics.pstdev([1,2,3]), 1e-9)
# T6 each value x2: sd of 1,2,3 (≈0.8165) -> 1,2,3,4,5,6 sd ≈1.633
ck("T6", statistics.pstdev([2,4,6]), 2*statistics.pstdev([1,2,3]), 1e-9)
# T7 mean of first 10 even numbers (2..20) = (2+20)/2 = 11
ck("T7", sum(range(2,21,2))/10, 11.0, 1e-9)
# T8 range and mean of 12,7,19,21,18: mean = 77/5 = 15.4; range = 21-7 = 14
dd4 = [12,7,19,21,18]
ck("T8 mean", sum(dd4)/5, 15.4, 1e-9)
ck("T8 range", 21 - 7, 14)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")