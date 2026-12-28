"""Verify every calculation for Math 22 — Probability, Permutations & Combinations.
Run: python verify_math_22.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

def nCr(n, r):
    return math.comb(n, r)

def nPr(n, r):
    return math.perm(n, r)

# ---------- worked examples ----------
# WE1: P(even on die) = 3/6 = 1/2
ck("WE1", 3/6, 0.5, 1e-9)
# WE2: P(not A) = 1 - P(A): 1 - 1/3 = 2/3
ck("WE2", 1 - 1/3, 2/3, 1e-9)
# WE3: P(A or B) mutually exclusive: 1/6 + 1/6 = 1/3
ck("WE3", 1/6 + 1/6, 1/3, 1e-9)
# WE4: P(A or B) not exclusive: P(A)+P(B)-P(A and B): 0.4+0.3-0.1 = 0.6
ck("WE4", 0.4 + 0.3 - 0.1, 0.6, 1e-9)
# WE5: independent AND: 1/2 * 1/3 = 1/6
ck("WE5", 0.5 * (1/3), 1/6, 1e-9)
# WE6: tree diagram: 2 coins, P(exactly one head) = 2/4 = 1/2
ck("WE6", 2/4, 0.5, 1e-9)
# WE7: 5! = 120 arrangements
ck("WE7", math.factorial(5), 120)
# WE8: P(4 people, specific order) = 1/24
ck("WE8", 1/24, 1/24, 1e-9)
# WE9: nPr: 5P2 = 20
ck("WE9", nPr(5, 2), 20)
# WE10: nCr: 5C2 = 10
ck("WE10", nCr(5, 2), 10)
# WE11: P(choose 2 from 5 are specific pair)... committee: choose 2 from 5 = 10 ways
ck("WE11", nCr(5, 2), 10)
# WE12: P(sum 7 with two dice) = 6/36 = 1/6
ck("WE12", 6/36, 1/6, 1e-9)
# WE13: dependent: 3 red 2 blue, P(both red without replacement) = 3/5 * 2/4 = 6/20 = 3/10
ck("WE13", (3/5) * (2/4), 0.3, 1e-9)
# WE14: P(ace from 52-card deck) = 4/52 = 1/13
ck("WE14", 4/52, 1/13, 1e-9)
# WE15: P(two aces without replacement) = 4/52 * 3/51 = 12/2652 = 1/221
ck("WE15", (4/52) * (3/51), 1/221, 1e-9)

# ---------- objective questions ----------
# Q1 P(even) on a die = 1/2 (A 1/6 B 1/3 C 1/2 D 2/3) -> C
ck("Q1", 3/6, 0.5, 1e-9)
# Q2 P(not A) when P(A)=0.25 -> 0.75 (A 0.25 B 0.5 C 0.75 D 1.25) -> C
ck("Q2", 1 - 0.25, 0.75, 1e-9)
# Q3 P(5 or 6 on die) = 2/6 = 1/3 (A 1/6 B 1/3 C 1/2 D 2/3) -> B
ck("Q3", 2/6, 1/3, 1e-9)
# Q4 4! = 24 (A 12 B 16 C 24 D 10) -> C
ck("Q4", math.factorial(4), 24)
# Q5 6P2 = 30 (A 15 B 30 C 36 D 12) -> B
ck("Q5", nPr(6, 2), 30)
# Q6 6C2 = 15 (A 15 B 30 C 12 D 36) -> A
ck("Q6", nCr(6, 2), 15)
# Q7 P(two heads, two coins) = 1/4 (A 1/2 B 1/3 C 1/4 D 3/4) -> C
ck("Q7", 0.5*0.5, 0.25, 1e-9)
# Q8 P(sum 8 with two dice): outcomes (2,6),(3,5),(4,4),(5,3),(6,2) = 5/36 (A 5/36 B 1/6 C 4/36 D 7/36) -> A
ck("Q8", 5/36, 5/36, 1e-9)
# Q9 P(ace) from deck = 1/13 (A 1/52 B 1/13 C 4/13 D 1/4) -> B
ck("Q9", 4/52, 1/13, 1e-9)
# Q10 arrangements of the letters of "BOOK": 4!/2! = 12 (A 24 B 12 C 6 D 48) -> B
ck("Q10", math.factorial(4)//2, 12)
# Q11 P(no head in 3 flips) = 1/8 (A 1/8 B 1/4 C 3/8 D 1/2) -> A
ck("Q11", 0.5**3, 0.125, 1e-9)
# Q12 P(at least one head in 3 flips) = 7/8 (A 1/8 B 3/8 C 1/2 D 7/8) -> D
ck("Q12", 1 - 1/8, 7/8, 1e-9)
# Q13 choose 2 from 8 = 28 (A 56 B 28 C 24 D 16) -> B
ck("Q13", nCr(8, 2), 28)
# Q14 3 red 2 blue: P(both red, no replacement) = 3/10 (A 3/10 B 9/25 C 1/5 D 2/5) -> A
ck("Q14", (3/5)*(2/4), 0.3, 1e-9)
# Q15 P(king or heart from deck): kings 4, hearts 13, heart-king 1 -> (4+13-1)/52 = 16/52 = 4/13 (A 4/13 B 17/52 C 1/13 D 13/52) -> A
ck("Q15", (4 + 13 - 1)/52, 4/13, 1e-9)

# ---------- theory questions ----------
# T1 P(at least one head in 3 flips) = 7/8
ck("T1", 1 - 0.125, 0.875, 1e-9)
# T2 3 specific people together in a row of 6: treat as block: 4! arrangements x 3! internal = 24x6 = 144; total 6! = 720; probability = 144/720 = 1/5
ck("T2 block", math.factorial(4) * math.factorial(3), 144)
ck("T2 total", math.factorial(6), 720)
ck("T2 prob", 144/720, 0.2, 1e-9)
# T3 conditional: P(heart | red) = 13/26 = 1/2
ck("T3", 13/26, 0.5, 1e-9)
# T4 8C2 = 28
ck("T4", nCr(8, 2), 28)
# T5 20 items, 3 defective: P(both drawn defective) = 3/20 * 2/19 = 6/380 = 3/190
ck("T5", (3/20)*(2/19), 3/190, 1e-9)
# T6 P(even or >4 on die): even {2,4,6}, >4 {5,6}; union {2,4,5,6} = 4/6 = 2/3
ck("T6", 4/6, 2/3, 1e-9)
ck("T6 formula", 3/6 + 2/6 - 1/6, 2/3, 1e-9)  # P(even)=3/6, P(>4)=2/6 ({5,6}), P(both)=1/6 ({6})
# T7 bag 5 red 5 blue: P(two red) = 5/10 * 4/9 = 20/90 = 2/9
ck("T7", (5/10)*(4/9), 2/9, 1e-9)
# T8 deck: P(two aces) = 1/221
ck("T8", (4/52)*(3/51), 1/221, 1e-9)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")