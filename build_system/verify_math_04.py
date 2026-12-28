"""Verify every calculation for Math 04 — Sets & Venn Diagrams.
Run: python verify_math_04.py   (must print ALL PASS)
"""
import sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: union of {1,2,3} and {3,4,5} = {1,2,3,4,5}
ck("WE1", sorted(set([1,2,3]) | set([3,4,5])), [1,2,3,4,5])
# WE2: intersection = {3}
ck("WE2", sorted(set([1,2,3]) & set([3,4,5])), [3])
# WE3: n(A)=40, n(B)=30, n(A∩B)=10 -> n(A∪B) = 60
ck("WE3", 40 + 30 - 10, 60)
# WE4: survey 100: Math 60, Eng 50, both 20 -> neither = 10
ck("WE4", 100 - (60 + 50 - 20), 10)
# WE5: three sets 50: P 20, C 25, B 20; PC 10, PB 8, CB 9, all 3 ->
#    exactly one = 20-10-8+3 + 25-10-9+3 + 20-8-9+3 = 5 + 9 + 6 = 20? compute
pc, pb, cb, all3 = 10, 8, 9, 3
only_p = 20 - pc - pb + all3
only_c = 25 - pc - cb + all3
only_b = 20 - pb - cb + all3
ck("WE5 only_p", only_p, 5)
ck("WE5 only_c", only_c, 9)
ck("WE5 only_b", only_b, 6)
ck("WE5 sum_one", only_p + only_c + only_b, 20)
# wait: 13+18+14 = 45. verify inclusion-exclusion total:
# at least one = 20+25+20 -10-8-9 +3 = 41; neither = 50-41 = 9
at_least_one = 20 + 25 + 20 - pc - pb - cb + all3
ck("WE5 at_least_one", at_least_one, 41)
ck("WE5 neither", 50 - at_least_one, 9)
# WE6: complement: U=30, A=18 -> A' = 12
ck("WE6", 30 - 18, 12)
# WE7: subset count: set with 4 elements has 2^4 = 16 subsets
ck("WE7", 2**4, 16)

# ---------- objective questions ----------
# Q1 U={1..10}, A={2,4,6,8,10}, B={1,2,3,4,5}: A∩B = {2,4} (A {2,4} B {1..5} C {2,4,6,8,10} D {1,3,5}) -> A
ck("Q1", sorted(set([2,4,6,8,10]) & set([1,2,3,4,5])), [2,4])
# Q2 n(A)=25, n(B)=20, n(A∩B)=8 -> n(A∪B) = 37 (A 45 B 37 C 53 D 13) -> B
ck("Q2", 25 + 20 - 8, 37)
# Q3 n(A∪B)=50, n(A)=30, n(B)=25 -> n(A∩B) = 5 (A 5 B 15 C 25 D 55) -> A
ck("Q3", 30 + 25 - 50, 5)
# Q4 if A ⊆ B then A∪B = B (A B B∪A... options: A. A B. B C. empty D. U) -> B
ck("Q4 subset union", sorted(set([1,2]) | set([1,2,3,4])), [1,2,3,4])
# Q5 40 students: football 25, netball 20, both 10 -> neither = 5 (A 5 B 10 C 15 D 25) -> A
ck("Q5", 40 - (25 + 20 - 10), 5)
# Q6 U={1..20}, multiples of 2 = 10 elements, multiples of 3 = 6, multiples of 6 = 3 ->
#    multiples of 2 or 3 = 13 (A 13 B 16 C 10 D 6) -> A
ck("Q6", len([x for x in range(1,21) if x%2==0 or x%3==0]), 13)
ck("Q6b check", 10 + 6 - 3, 13)
# Q7 n(P∩Q)=12, n(P∪Q)=28, n(P)=20 -> n(Q) = 20 (A 8 B 12 C 20 D 40) -> C
ck("Q7", 28 - 20 + 12, 20)
# Q8 set {a,b,c} has how many subsets? 8 (A 3 B 6 C 8 D 9) -> C
ck("Q8", 2**3, 8)
# Q9 60 pupils: chemistry 35, biology 38, both 22 -> neither = 9 (A 9 B 11 C 19 D 22) -> A
ck("Q9", 60 - (35 + 38 - 22), 9)
# Q10 A={x: x<6, x natural incl 0}? use integers 1..: A = {1,2,3,4,5}; which is TRUE: A ⊆ {x: x<7} (A True...)
#     options: A. 5 ∈ A is false B. A ⊆ {1..5} true C. {3} ∈ A D. A = {0,1,..5} -> B
ck("Q10", sorted([x for x in range(1,6)]), [1,2,3,4,5])
# Q11 45 students: music 28, drama 22, both 10 -> only music = 18 (A 10 B 12 C 18 D 28) -> C
ck("Q11", 28 - 10, 18)
# Q12 n(A)=15, n(B)=12, n(A∪B)=20 -> n(A∩B) = 7 (A 5 B 7 C 8 D 27) -> B
ck("Q12", 15 + 12 - 20, 7)
# Q13 complement: n(U)=50, n(A)=32, n(B)=25, n(A∩B)=10 -> (A∪B)' = 3 (A 3 B 7 C 13 D 23) -> A
ck("Q13", 50 - (32 + 25 - 10), 3)
# Q14 which region represents "A only" in a 2-set Venn? options -> A only = A minus B (A. n(A)-n(A∩B)) -> A
ck("Q14", 28 - 10, 18)
# Q15 30 students: rugby 18, football 15, both 7 -> only rugby = 11 (A 7 B 11 C 18 D 26) -> B
ck("Q15", 18 - 7, 11)

# ---------- theory questions ----------
# T1 80 students: physics 45, chemistry 40, both 25 -> neither = 20
ck("T1", 80 - (45 + 40 - 25), 20)
# T2 120 pupils: French 70, Igbo 65, Hausa 55; F∩I 30, F∩H 25, I∩H 20, all 10 ->
#    at least one = 70+65+55-30-25-20+10 = 125 > 120? compute: 190-75+10 = 125. Hmm > 120 -> invalid!
#    fix numbers: F 70, I 65, H 55 -> sum 190; pairs 30+25+20=75; all 10 -> 190-75+10=125 >120. BAD.
#    adjust: F 60, I 55, H 50; FI 25, FH 20, IH 15, all 8 -> 165-60+8 = 113; neither = 120-113 = 7
ck("T2 sum", 60 + 55 + 50, 165)
ck("T2 at_least_one", 165 - 25 - 20 - 15 + 8, 113)
ck("T2 neither", 120 - 113, 7)
# T3 exactly-two for T2 sets: FI only = 25-8=17, FH only = 20-8=12, IH only = 15-8=7 -> total 36
ck("T3", (25-8) + (20-8) + (15-8), 36)
# T4 U=40, n(A)=22, n(B)=20, n(A∩B)=8 -> n((A∩B)') = 32
ck("T4", 40 - 8, 32)
# T5 50 candidates: passed Math 32, English 30, both 20 -> passed at least one = 42; neither = 8
ck("T5 at_least", 32 + 30 - 20, 42)
ck("T5 neither", 50 - 42, 8)
# T6 A={factors of 12}, B={factors of 18}: list and intersection
f12 = sorted([x for x in range(1,13) if 12%x==0])
f18 = sorted([x for x in range(1,19) if 18%x==0])
ck("T6 A", f12, [1,2,3,4,6,12])
ck("T6 B", f18, [1,2,3,6,9,18])
ck("T6 A∩B", sorted(set(f12)&set(f18)), [1,2,3,6])
# T7 survey 100: tea 60, coffee 50, both 20 -> neither 10 (cross to probability: P(neither)=0.1)
ck("T7", 100 - (60 + 50 - 20), 10)
ck("T7 prob", 10/100, 0.1, 1e-9)
# T8 65 students: 30 play chess, 25 play ludo, 12 play both -> only chess = 18; neither = 22
ck("T8 only_chess", 30 - 12, 18)
ck("T8 neither", 65 - (30 + 25 - 12), 22)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")