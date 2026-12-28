"""Verify every calculation for Math 09 — Binary Operations.
Run: python verify_math_09.py   (must print ALL PASS)
"""
import sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: a*b = a + 2b on integers; 1*2 = 5, 2*1 = 4 -> not commutative
ck("WE1 1*2", 1 + 2*2, 5)
ck("WE1 2*1", 2 + 2*1, 4)
# WE2: associativity of a*b = a + 2b: (1*2)*3 = 5*3 = 11; 1*(2*3) = 1*8 = 17 -> not associative
ck("WE2 (1*2)*3", (1 + 2*2) + 2*3, 11)
ck("WE2 1*(2*3)", 1 + 2*(2 + 2*3), 17)
# WE3: identity of a*b = a + 2b: a*e = a + 2e = a -> e = 0; e*a = 0 + 2a = 2a != a -> NOT two-sided; e=0 only right
ck("WE3 right identity", 7 + 2*0, 7)
ck("WE3 left fails", 0 + 2*7, 14)
# WE4: identity of a*b = a + b - 3: a*e = a + e - 3 = a -> e = 3; check e*a = 3 + a - 3 = a ✓ two-sided
ck("WE4 e", 3, 3)
ck("WE4 check", 7 + 3 - 3, 7)
ck("WE4 check2", 3 + 7 - 3, 7)
# WE5: inverse of 5 under a*b = a + b - 6: 5*x = 0 -> 5 + x - 6 = 0 -> x = 1
ck("WE5", 5 + 1 - 6, 0)
# WE6: a*b = ab + 1: identity e: a*e = ae + 1 = a -> ae = a-1 -> not constant... test e=0: a*0 = 1 != a.
#   solve: need ae + 1 = a for ALL a -> impossible unless... a*e+1=a -> e = (a-1)/a depends on a -> NO identity.
#   Actually check a=2: 2e+1=2 -> e=1/2; a=3: 3e+1=3 -> e=2/3. Different -> no identity.
ck("WE6 e@2", 2*0.5 + 1, 2.0, 1e-9)
ck("WE6 e@3", 3*(2/3) + 1, 3.0, 1e-9)
# WE7: closure: addition on odd integers: 3+5=8 even -> not closed
ck("WE7 odd sum", 3 + 5, 8)
ck("WE7 even?", 8 % 2, 0)

# ---------- objective questions ----------
# Q1 a*b = a + b on Z: identity = 0 (A 0 B 1 C -1 D 2) -> A
ck("Q1", 7 + 0, 7)
# Q2 a*b = a - b on Z: commutative? (A yes B no) -> B
ck("Q2 3-2", 3 - 2, 1)
ck("Q2 2-3", 2 - 3, -1)
# Q3 a*b = ab + 1 on Z: identity e: ae+1=a for all a -> no identity (A 0 B 1 C -1 D none) -> D
ck("Q3 a=2 e=1/2", 2*0.5 + 1, 2.0, 1e-9)
ck("Q3 a=3 e=2/3", 3*(2/3) + 1, 3.0, 1e-9)
# Q4 a*b = ab on Z: commutative? (A no B yes) -> B
ck("Q4", 3*4, 4*3)
# Q5 a*b = a + b + 2: identity e: a + e + 2 = a -> e = -2 (A 2 B -2 C 0 D 1) -> B
ck("Q5", 7 + (-2) + 2, 7)
# Q6 a*b = a - b associative? (3-2)-1 = 0; 3-(2-1) = 2 -> no (A yes B no) -> B
ck("Q6 left", (3 - 2) - 1, 0)
ck("Q6 right", 3 - (2 - 1), 2)
# Q7 subtraction on positive integers closed? 2-5=-3 not positive (A yes B no) -> B
ck("Q7", 2 - 5, -3)
# Q8 a*b = max(a,b) on {1,2,3}: (1*2)*3 vs 1*(2*3): max(2,3)=3; max(1,3)=3 -> associative (A yes B no) -> A
ck("Q8 left", max(max(1, 2), 3), 3)
ck("Q8 right", max(1, max(2, 3)), 3)
# Q9 table: set {a,b}, a*b=a, a*b... table: a*a=a, a*b=b, b*a=b, b*b=a. identity? e with e*x=x: a works (a*a=a, a*b=b) -> a is identity (A a B b C both D none) -> A
ck("Q9 a*a", "a", "a")
ck("Q9 a*b", "b", "b")
# Q10 a*b = (a+b)/2 on Q commutative? (A no B yes) -> B
ck("Q10", (1 + 2)/2, (2 + 1)/2, 1e-9)
# Q11 a*b = a + b - 6: inverse of 5 -> 1 (A 1 B -1 C 5 D 6) -> A
ck("Q11", 5 + 1 - 6, 0)
# Q12 max(a,b) on non-negative integers: identity = 0 (A 0 B 1 C none D -1) -> A (max(a,0)=a for a>=0)
ck("Q12", max(5, 0), 5)
# Q13 a*b = ab: inverse of 3 (multiplicative) = 1/3 (A 1/3 B 3 C -3 D 1) -> A
ck("Q13", 3 * (1/3), 1.0, 1e-9)
# Q14 a*b = a + 2b: 3*4 = 11 (A 11 B 10 C 7 D 12) -> A
ck("Q14", 3 + 2*4, 11)
# Q15 which operation IS associative on Z? a*b=a-b (no), a*b=ab (yes), a*b=a+b... a+b IS associative.
#   options: A a-b B a/b C ab D a-b again... use: A (a-b) B (a÷b) C (ab) D (a+b+1)? a+b+1: (a+b+1)+c+1 vs a+(b+c+1)+1 -> a+b+c+2 vs a+b+c+2 -> also associative!
#   pick clean: A a-b B a/b C ab D none -> C
ck("Q15 assoc", (2*3)*4, 2*(3*4))

# ---------- theory questions ----------
# T1 a*b = a + 2b: commutative? 1*2=5, 2*1=4 -> no
ck("T1a", 1 + 2*2, 5)
ck("T1b", 2 + 2*1, 4)
# T2 a*b = ab + b: identity e: ae + b... a*e = ae + e = a -> e(a+1) = a -> depends on a -> check e=0: a*0 = 0 != a. no identity? 
#   wait a*b = ab + b = b(a+1). identity needs b(a+1)=b for all b -> a+1=1 -> a=0. and a*(e): e( a+1)... 
#   two-sided: need a*e = a AND e*a = a. a*e = ae + e = e(a+1) = a -> e = a/(a+1) depends on a -> NO identity.
#   Hmm but intended answer? Let's instead use a*b = ab + a + b + 1? Too complex. Change T2:
# T2 (revised): a*b = ab + b + 1? still messy. Use standard: a*b = a + b + ab. identity: a*e = a + e + ae = a -> e(1+a) = 0 -> e=0 works for all a: a*0 = a + 0 + 0 = a ✓; 0*a = a ✓. identity = 0.
ck("T2 a*0", 5 + 0 + 5*0, 5)
ck("T2 0*a", 0 + 7 + 0*7, 7)
# T3 a*b = a - b on Z associative? (3-2)-1=0 vs 3-(2-1)=2 -> no
ck("T3 left", (3 - 2) - 1, 0)
ck("T3 right", 3 - (2 - 1), 2)
# T4 closure of addition on even integers: 2+4=6 even -> closed
ck("T4", (2 + 4) % 2, 0)
# T5 a*b = a + b - 6: inverse of 5 is 1
ck("T5", 5 + 1 - 6, 0)
# T6 a*b = max(a,b) on N0: identity 0; also commutative and associative
ck("T6 comm", max(3, 7), max(7, 3))
ck("T6 assoc", max(max(1, 5), 9), max(1, max(5, 9)))
ck("T6 identity", max(6, 0), 6)
# T7 a*b = ab on Q nonzero: inverse of 2/3 is 3/2
ck("T7", (2/3) * (3/2), 1.0, 1e-9)
# T8 a*b = a + b + 2: identity e = -2; inverse of 7: 7 + x + 2 = -2 -> x = -11
ck("T8 e", -2, -2)
ck("T8 inverse", 7 + (-11) + 2, -2)  # must equal e = -2

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")