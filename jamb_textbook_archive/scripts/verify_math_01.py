"""Verify EVERY number in Math 01 (Number Bases & Modular Arithmetic).
Each check uses exact integer arithmetic; tolerance helper for any float work.
Run: python scripts/verify_math_01.py  -> prints 'ALL CHECKS PASSED' or fails.
"""
TOL = 1e-5

def close(got, expected):
    assert abs(got - expected) < TOL, f"got {got}, expected {expected}"

def b2d(s, b):
    """string in base b -> int"""
    n = 0
    for ch in s:
        n = n * b + int(ch)
    return n

def d2b(n, b):
    """int -> string in base b"""
    if n == 0:
        return "0"
    out = ""
    while n > 0:
        out = str(n % b) + out
        n //= b
    return out

checks = []
def ck(label, got, expected):
    assert got == expected, f"{label}: got {got!r}, expected {expected!r}"
    checks.append(label)

# ---------------- worked examples ----------------
# W1: 11011_2 -> base 10
ck("W1 11011_2", b2d("11011", 2), 27)
# W2: 325_7 -> base 10  (3*49 + 2*7 + 5)
ck("W2 325_7", b2d("325", 7), 166)
# W3: 200_10 -> base 5
ck("W3 200->base5", d2b(200, 5), "1300")
# W4: 1730_8 -> base 10
ck("W4 1730_8", b2d("1730", 8), 984)
# W5: 456_10 -> base 8
ck("W5 456->base8", d2b(456, 8), "710")
# W6: 34_5 + 23_5 = 112_5
ck("W6 add base5", b2d("34", 5) + b2d("23", 5), b2d("112", 5))
# W7: 42_5 x 3_5 = 231_5   (22 x 3 = 66 = 2*25 + 3*5 + 1)
ck("W7 mul base5", b2d("42", 5) * b2d("3", 5), b2d("231", 5))
# W8: 2^100 mod 7  (period 3; 100 = 33*3 + 1 -> 2^1)
ck("W8 2^100 mod7", pow(2, 100, 7), 2)
assert pow(2, 3, 7) == 1  # period of 2 mod 7 is 3
ck("W8 100 mod 3", 100 % 3, 1)
# W9: 10^100 mod 7 = 4 ; Wednesday(3) + 4 = Sunday(0)
ck("W9 10^100 mod7", pow(10, 100, 7), 4)
ck("W9 day", (3 + 4) % 7, 0)
# W10: -17 mod 5 = 3
ck("W10 -17 mod5", (-17) % 5, 3)
# W11: 3x = 4 (mod 7) -> x = 6
ck("W11 solve 3x=4 mod7", (3 * 6) % 7, 4)
for x in range(7):
    if x != 6:
        assert (3 * x) % 7 != 4, "uniqueness failed"
# W12: 1pq_8 = 73_10 -> p=1, q=1
ck("W12 111_8", b2d("111", 8), 73)
assert 1 * 64 + 1 * 8 + 1 == 73

# ---------------- objective questions ----------------
# Q1: 10110_2
ck("Q1 10110_2", b2d("10110", 2), 22)
# Q2: 243_5
ck("Q2 243_5", b2d("243", 5), 73)
# Q3: 358_10 -> base 3
ck("Q3 358->base3", d2b(358, 3), "111021")
# Q4: 21_5 = 11 -> base 2
ck("Q4 21_5->base2", d2b(b2d("21", 5), 2), "1011")
# Q5: 2^50 mod 5  (period 4; 50 mod 4 = 2 -> 4)
ck("Q5 2^50 mod5", pow(2, 50, 5), 4)
assert pow(2, 4, 5) == 1
# Q6: 7^2027 mod 10 (period 4; 2027 mod 4 = 3 -> 7^3=343 -> 3)
ck("Q6 7^2027 mod10", pow(7, 2027, 10), 3)
assert 2027 % 4 == 3
# Q7: Thursday + 10^50 days: 10^50 mod 7 = 3^50 mod 7 ; 50 mod 6 = 2 -> 3^2=9 -> 2 ; Thu(4)+2=Sat(6)
ck("Q7 10^50 mod7", pow(10, 50, 7), 2)
assert 50 % 6 == 2
assert pow(3, 6, 7) == 1
ck("Q7 day", (4 + 2) % 7, 6)  # Sat = 6 with Sun=0; Thu=4
# Q8: -23 mod 8 = 1
ck("Q8 -23 mod8", (-23) % 8, 1)
# Q9: 5x = 3 (mod 7) -> x = 2  (inv of 5 is 3)
ck("Q9 inv5mod7", (5 * 3) % 7, 1)
ck("Q9 solve", (5 * 2) % 7, 3)
# Q10: 64 = 2^6 -> base 2 representation 1000000
ck("Q10 64->base2", d2b(64, 2), "1000000")
# Q11: 25_b = 23_10 -> 2b + 5 = 23 -> b = 9
ck("Q11 b=9", 2 * 9 + 5, 23)
# Q12: 45_6 + 34_6 = 123_6
ck("Q12 45_6+34_6", b2d("45", 6) + b2d("34", 6), b2d("123", 6))
# Q13: 72_8 - 45_8 = 25_8
ck("Q13 72_8-45_8", b2d("72", 8) - b2d("45", 8), b2d("25", 8))
# Q14: 23_4 x 2_4 = 112_4
ck("Q14 23_4x2_4", b2d("23", 4) * b2d("2", 4), b2d("112", 4))
# Q15: number of binary digits of 1000_10 : 2^9=512 <=1000< 1024=2^10 -> 10 digits
ck("Q15 digits", len(d2b(1000, 2)), 10)
assert 2**9 <= 1000 < 2**10
# Q16: 3^100 mod 8 : 3^2=9=1 mod 8, period 2, 100 even -> 1
ck("Q16 3^100 mod8", pow(3, 100, 8), 1)
assert pow(3, 2, 8) == 1
# Q17: 123456 mod 9 = digit sum 1+2+3+4+5+6 = 21 -> 3
ck("Q17 123456 mod9", 123456 % 9, 3)
assert sum(int(c) for c in "123456") == 21 and 21 % 9 == 3
# Q18: bits for 40 values: 2^5=32 < 40 <= 64 = 2^6 -> 6
ck("Q18 bits", 6, 6)
assert 2**5 < 40 <= 2**6

# ---------------- theory questions ----------------
# T1: 1101101_2, 777_8 ; 365_10 -> base2, base8
ck("T1 1101101_2", b2d("1101101", 2), 109)
ck("T1 777_8", b2d("777", 8), 511)
ck("T1 365->base2", d2b(365, 2), "101101101")
ck("T1 365->base8", d2b(365, 8), "555")
# T2: 2^x = 4 (mod 7) -> x = 2 (mod 3)
sols = [x for x in range(1, 13) if pow(2, x, 7) == 4]
assert sols == [2, 5, 8, 11], sols
# T3: 3^2027 + 7^2027 mod 5
ck("T3 3^2027 mod5", pow(3, 2027, 5), 2)
ck("T3 7^2027 mod5", pow(7, 2027, 5), 3)
ck("T3 sum mod5", (pow(3, 2027, 5) + pow(7, 2027, 5)) % 5, 0)
# T4: Jan 1 2027 weekday, and June 15 2027
import datetime
d1 = datetime.date(2027, 1, 1)
d2 = datetime.date(2027, 6, 15)
ck("T4 Jan1 weekday (Fri=4)", d1.weekday(), 4)  # Mon=0..Fri=4
diff = (d2 - d1).days
ck("T4 day diff", diff, 165)
ck("T4 165 mod 7", 165 % 7, 4)
ck("T4 Jun15 weekday (Tue=1)", d2.weekday(), 1)
assert (4 + 4) % 7 == 1
# T5: ab_9 = 47_10 -> a=5, b=2
ck("T5 52_9", b2d("52", 9), 47)
pairs = [(a, b) for a in range(1, 9) for b in range(9) if 9 * a + b == 47]
assert pairs == [(5, 2)], pairs
# T6: -41 mod 6 = 1 ; floor(-41/6) = -7 ; -41 = -7*6 + 1
ck("T6 -41 mod6", (-41) % 6, 1)
assert -41 == (-7) * 6 + 1
assert (-41 // 6) == -7
ck("T6 41 mod6", 41 % 6, 5)
# T7: CRT N=23
ck("T7 23 mod5", 23 % 5, 3)
ck("T7 23 mod7", 23 % 7, 2)
smaller = [n for n in range(1, 23) if n % 5 == 3 and n % 7 == 2]
assert smaller == [], smaller
# T8: sequence a1=2, a_{n+1} = a_n^2 mod 11 ; cycle after a1: [4,5,3,9]
seq = [2]
for _ in range(12):
    seq.append(seq[-1] ** 2 % 11)
assert seq[:6] == [2, 4, 5, 3, 9, 4], seq
cycle = [4, 5, 3, 9]
n2027 = cycle[(2027 - 2) % 4]
ck("T8 term2027", n2027, 5)
total = 2 + (99 // 4) * sum(cycle) + sum(cycle[:99 % 4])
ck("T8 sum first100", total, 518)
assert (2027 - 2) % 4 == 1 and 99 == 24 * 4 + 3

# ---------------- distractor sanity (wrong options must be wrong) ----------------
ck("D Q1 wrong 26", b2d("11010", 2) , 26)   # plausible wrong answer corresponds to 11010_2
assert b2d("10110", 2) != 26 and b2d("10110", 2) != 18 and b2d("10110", 2) != 30
assert b2d("243", 5) != 63 and b2d("243", 5) != 68 and b2d("243", 5) != 78
assert pow(2, 50, 5) != 2 and pow(2, 50, 5) != 3 and pow(2, 50, 5) != 1
assert d2b(365, 2) != "101101100" and d2b(365, 2) != "101101011"

print(f"ALL {len(checks)} CHECKS PASSED")