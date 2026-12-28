"""Verify every calculation for Math 08 — Progressions (A.P. & G.P.).
Run: python verify_math_08.py   (must print ALL PASS)
"""
import sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: A.P. 3,7,11,... a=3 d=4; T10 = 3+9*4 = 39
ck("WE1 T10", 3 + 9*4, 39)
# WE2: S10 = 10/2 (2*3 + 9*4) = 5*42 = 210
ck("WE2 S10", 10/2*(2*3 + 9*4), 210.0, 1e-9)
# WE3: G.P. 2,6,18,... a=2 r=3; T5 = 2*3^4 = 162
ck("WE3 T5", 2*3**4, 162)
# WE4: S4 = 2(3^4-1)/(3-1) = 2*80/2 = 80
ck("WE4 S4", 2*(3**4 - 1)/(3 - 1), 80.0, 1e-9)
# WE5: middle term / arithmetic mean: mean of 7 and 19 = 13; 13 is AP mean of 7,13,19
ck("WE5", (7 + 19)/2, 13.0, 1e-9)
# WE6: geometric mean of 4 and 16 = sqrt(64) = 8 (positive)
ck("WE6", (4*16)**0.5, 8.0, 1e-9)
# WE7: T_n of A.P. 5, 8, 11,... = 3n + 2; check T4 = 14
ck("WE7 formula", 3*4 + 2, 14)
ck("WE7 direct", 5 + 3*3, 14)
# WE8: sum of first 20 positive integers = 20*21/2 = 210
ck("WE8", 20*21/2, 210.0, 1e-9)

# ---------- objective questions ----------
# Q1 A.P. 5, 9, 13,... d = 4 (A 3 B 4 C 5 D 9) -> B
ck("Q1", 9 - 5, 4)
# Q2 T20 of A.P. a=2, d=3: 2+19*3 = 59 (A 59 B 62 C 57 D 60) -> A
ck("Q2", 2 + 19*3, 59)
# Q3 S15 of A.P. a=1, d=2: 15/2(2+28) = 15*15 = 225 (A 225 B 240 C 210 D 230) -> A
ck("Q3", 15/2*(2*1 + 14*2), 225.0, 1e-9)
# Q4 G.P. 3, 6, 12,... r = 2 (A 2 B 3 C 6 D 1/2) -> A
ck("Q4", 6/3, 2.0, 1e-9)
# Q5 T6 of G.P. a=1, r=2: 2^5 = 32 (A 16 B 32 C 64 D 12) -> B
ck("Q5", 1*2**5, 32)
# Q6 S8 of G.P. a=1, r=2: (2^8-1)/(2-1) = 255 (A 128 B 255 C 256 D 511) -> B
ck("Q6", (2**8 - 1)/(2 - 1), 255)
# Q7 11th term of 4, 9, 14,...: 4+10*5 = 54 (A 54 B 59 C 49 D 55) -> A
ck("Q7", 4 + 10*5, 54)
# Q8 which is a G.P.? 2,4,8,16 (A) vs 2,4,6,8 (B) vs 1,4,9,16 (C) vs 3,6,9,12 (D) -> A
ck("Q8 ratio1", 4/2, 2.0, 1e-9)
ck("Q8 ratio2", 8/4, 2.0, 1e-9)
ck("Q8 ratio3", 16/8, 2.0, 1e-9)
# Q9 sum of first 10 positive even numbers: 2+4+...+20 = 10/2(2+20) = 110 (A 110 B 100 C 120 D 90) -> A
ck("Q9", 10/2*(2 + 20), 110.0, 1e-9)
# Q10 T_n of A.P. 7, 10, 13,... = 3n + 4; T8 = 28 (A 28 B 25 C 31 D 24) -> A
ck("Q10", 3*8 + 4, 28)
# Q11 geometric mean of 9 and 16 = 12 (A 12.5 B 12 C 25 D 10) -> B
ck("Q11", (9*16)**0.5, 12.0, 1e-9)
# Q12 if 3rd term of an A.P. is 10 and 6th term is 19: d = 3, a = 4 (A a=4,d=3 B a=3,d=4 C a=4,d=4 D a=1,d=3) -> A
# T3 = a+2d = 10; T6 = a+5d = 19; subtract: 3d = 9 -> d=3; a = 10-6 = 4
ck("Q12 d", (19 - 10)/3, 3.0, 1e-9)
ck("Q12 a", 10 - 2*3, 4)
# Q13 S_n of G.P. a=3, r=2, n=5: 3(2^5-1)/(2-1) = 3*31 = 93 (A 93 B 96 C 48 D 63) -> A
ck("Q13", 3*(2**5 - 1)/(2 - 1), 93)
# Q14 the A.P. whose T_n = 4n - 1: first term 3, d = 4 (A 3,4 B 4,3 C 3,1 D 1,4) -> A
ck("Q14 T1", 4*1 - 1, 3)
ck("Q14 T2", 4*2 - 1, 7)
ck("Q14 d", 7 - 3, 4)
# Q15 number of terms in A.P. 3, 7, ..., 95: (95-3)/4 + 1 = 24 (A 24 B 23 C 25 D 22) -> A
ck("Q15", (95 - 3)//4 + 1, 24)

# ---------- theory questions ----------
# T1 A.P. 8, 5, 2,... d = -3; T15 = 8 + 14*(-3) = -34
ck("T1 d", 5 - 8, -3)
ck("T1 T15", 8 + 14*(-3), -34)
# T2 S12 of A.P. a=5, d=3: 12/2(10 + 33) = 6*43 = 258
ck("T2", 12/2*(2*5 + 11*3), 258.0, 1e-9)
# T3 G.P. 5, 15, 45,... r=3; T7 = 5*3^6 = 3645
ck("T3", 5*3**6, 3645)
# T4 sum of A.P. 2, 5, 8, ... to 20 terms: 20/2(4 + 57) = 10*61 = 610
ck("T4", 20/2*(2*2 + 19*3), 610.0, 1e-9)
# T5 geometric mean of 6 and 24 = 12
ck("T5", (6*24)**0.5, 12.0, 1e-9)
# T6 A.P. with T4 = 13, T9 = 28: 5d = 15 -> d = 3; a = 13 - 9 = 4; T20 = 4 + 19*3 = 61
ck("T6 d", (28 - 13)/5, 3.0, 1e-9)
ck("T6 a", 13 - 3*3, 4)
ck("T6 T20", 4 + 19*3, 61)
# T7 G.P. a=4, r=1/2, infinite sum = 4/(1-1/2) = 8 (converges since |r|<1)
ck("T7", 4/(1 - 0.5), 8.0, 1e-9)
# T8 S6 of G.P. a=2, r=3: 2(3^6-1)/2 = 728
ck("T8", 2*(3**6 - 1)/(3 - 1), 728.0, 1e-9)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")