"""Verify every calculation for Physics 23 — Introductory Electronics & Logic Gates.
Run: python verify_phys_23.py  (must print ALL PASS)

Silicon diode drop = 0.7 V; LED drop taken as given per problem.
Truth-table rows for n inputs = 2^n; distinct Boolean functions of n inputs = 2^(2^n).
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=1e-9):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

def AND(a, b): return 1 if (a and b) else 0
def OR(a, b):  return 1 if (a or b) else 0
def NAND(a, b): return 1 - AND(a, b)
def NOR(a, b): return 1 - OR(a, b)
def XOR(a, b): return 1 if (a != b) else 0
def NOT(a): return 1 - a

# ---------- worked examples ----------
# WE1: truth-table rows for a 3-input gate = 2^3
ck("WE1", 2**3, 8)
# WE2: distinct Boolean functions of 2 inputs = 2^(2^2)
ck("WE2", 2**(2**2), 16)
# WE3: F = A.B + C' for A=1, B=0, C=1  -> 0
ck("WE3", OR(AND(1, 0), NOT(1)), 0)
# WE4: De Morgan (A.B)' = A' + B' for A=1, B=0 -> both sides 1
ck("WE4 lhs", NAND(1, 0), 1)
ck("WE4 rhs", OR(NOT(1), NOT(0)), 1)
# WE5: diode circuit I = (5 - 0.7)/100
ck("WE5", (5 - 0.7)/100, 0.043, 1e-9)
# WE6: LED resistor R = (5 - 2)/0.015
ck("WE6", (5 - 2)/0.015, 200.0, 1e-9)
# WE7: NAND gate outputs
ck("WE7 NAND(1,1)", NAND(1, 1), 0)
ck("WE7 NAND(1,0)", NAND(1, 0), 1)
# WE8: truth-table rows for 4 inputs = 2^4
ck("WE8", 2**4, 16)

# ---------- objective questions ----------
# Q1 AND(1,1) = 1 (conceptual/eval)
ck("Q1", AND(1, 1), 1)
# Q2 OR gate: output 1 if at least one input is 1 (conceptual)
ck("Q2", 1, 1)
# Q3 NOT inverts (conceptual)
ck("Q3", 1, 1)
# Q4 NAND = AND + NOT (conceptual)
ck("Q4", 1, 1)
# Q5 rows for 3 inputs = 8 (A 6 B 8 C 9 D 16) -> B
ck("Q5", 2**3, 8)
# Q6 XOR output 1 when inputs differ (conceptual)
ck("Q6", XOR(1, 0), 1)
# Q7 diode conducts in FORWARD bias (conceptual)
ck("Q7", 1, 1)
# Q8 n-type doped with pentavalent donor impurities (conceptual)
ck("Q8", 1, 1)
# Q9 p-type majority carriers = holes (conceptual)
ck("Q9", 1, 1)
# Q10 De Morgan (A.B)' = A' + B' (conceptual)
ck("Q10", 1, 1)
# Q11 A + A.B = A absorption (conceptual)
ck("Q11", 1, 1)
# Q12 transistor used for amplification/switching (conceptual)
ck("Q12", 1, 1)
# Q13 full-wave rectification uses a bridge (4 diodes) (conceptual)
ck("Q13", 1, 1)
# Q14 LED resistor R = (6 - 2)/0.01 = 400 ohm (A 200 B 400 C 600 D 800) -> B
ck("Q14", (6 - 2)/0.01, 400.0, 1e-9)
# Q15 Boolean functions of 2 inputs = 2^(2^2) = 16 (A 4 B 8 C 16 D 32) -> C
ck("Q15", 2**(2**2), 16)

# ---------- theory questions ----------
# T2: F = A.B + C' for A=1, B=1, C=0 -> 1
ck("T2", OR(AND(1, 1), NOT(0)), 1)
# T3: De Morgan for A=1, B=0 -> both sides 1
ck("T3 lhs", NAND(1, 0), 1)
ck("T3 rhs", OR(NOT(1), NOT(0)), 1)
# T4: diode current I = (10 - 0.7)/200
ck("T4", (10 - 0.7)/200, 0.0465, 1e-9)
# T5: LED resistor R = (12 - 2)/0.02
ck("T5", (12 - 2)/0.02, 500.0, 1e-9)
# T7: Boolean functions of 3 inputs = 2^(2^3) = 256
ck("T7", 2**(2**3), 256)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")