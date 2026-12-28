"""Verify every calculation for Math 15 — Mensuration (Perimeters, Areas & Volumes).
Run: python verify_math_15.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

PI = math.pi

# ---------- worked examples ----------
# WE1: rectangle 8x5: perimeter 26, area 40
ck("WE1 perim", 2*(8+5), 26)
ck("WE1 area", 8*5, 40)
# WE2: circle r=7 (pi=22/7): circumference 44, area 154
ck("WE2 circ", 2*(22/7)*7, 44.0, 1e-9)
ck("WE2 area", (22/7)*7*7, 154.0, 1e-9)
# WE3: triangle base 10 height 6: area 30
ck("WE3", 0.5*10*6, 30.0, 1e-9)
# WE4: equilateral side 6: area = (√3/4)*36 = 9√3 ≈ 15.588
ck("WE4", (math.sqrt(3)/4)*36, 15.588457268119896, 1e-9)
# WE5: trapezium parallel 8,5 height 4: area = 0.5*(13)*4 = 26
ck("WE5", 0.5*(8+5)*4, 26.0, 1e-9)
# WE6: cylinder r=3.5 h=10 (22/7): volume = 22/7 * 12.25 * 10 = 385
ck("WE6 vol", (22/7)*3.5*3.5*10, 385.0, 1e-9)
ck("WE6 TSA", 2*(22/7)*3.5*(3.5+10), 297.0, 1e-9)  # 2*22/7*3.5*13.5 = 22*13.5 = 297
# WE7: cone r=3 h=7: vol = (1/3)*22/7*9*7 = 66
ck("WE7", (1/3)*(22/7)*9*7, 66.0, 1e-9)
# WE8: sphere r=3: surface = 4πr² = 4*22/7*9 = 792/7 ≈ 113.1429; volume = (4/3)πr³ = (4/3)*22/7*27 = 792/7 ≈ 113.1429 (coincidentally equal when r=3)
ck("WE8 surf", 4*(22/7)*9, 113.14285714285714, 1e-9)
ck("WE8 vol", (4/3)*(22/7)*27, 792/7, 1e-9)
# WE9: sector 60 deg r=7 (22/7): area = 60/360 * 154 = 154/6 ≈ 25.6667
ck("WE9", (60/360)*(22/7)*49, 154/6, 1e-9)
# WE10: arc 60 deg r=7: length = 60/360 * 44 = 44/6 ≈ 7.3333
ck("WE10", (60/360)*2*(22/7)*7, 44/6, 1e-9)

# ---------- objective questions ----------
# Q1 area of rectangle 12x7 = 84 (A 84 B 38 C 42 D 96) -> A
ck("Q1", 12*7, 84)
# Q2 perimeter of square side 9 = 36 (A 81 B 36 C 18 D 45) -> B
ck("Q2", 4*9, 36)
# Q3 circumference r=7 (22/7) = 44 (A 44 B 154 C 22 D 88) -> A
ck("Q3", 2*(22/7)*7, 44.0, 1e-9)
# Q4 area circle r=10 (pi=3.14) = 314 (A 314 B 62.8 C 31.4 D 628) -> A
ck("Q4", 3.14*100, 314.0, 1e-9)
# Q5 triangle base 12 height 5 = 30 (A 60 B 30 C 17 D 35) -> B
ck("Q5", 0.5*12*5, 30.0, 1e-9)
# Q6 equilateral side 4: area = 4√3 ≈ 6.928 (A 6.93 B 8 C 16 D 12) -> A
ck("Q6", (math.sqrt(3)/4)*16, 6.928203230275509, 1e-9)
# Q7 trapezium parallel 10,6 h=4: 32 (A 32 B 64 C 40 D 24) -> A
ck("Q7", 0.5*(10+6)*4, 32.0, 1e-9)
# Q8 cylinder r=7 h=10 (22/7): vol = 22/7*49*10 = 1540 (A 1540 B 154 C 440 C 3080) -> A
ck("Q8", (22/7)*49*10, 1540.0, 1e-9)
# Q9 cone r=3 h=7 (22/7): vol 66 (A 66 B 198 C 22 D 44) -> A
ck("Q9", (1/3)*(22/7)*9*7, 66.0, 1e-9)
# Q10 sphere r=3 surface (22/7) = 792/7 ≈ 113.14 (A 113.14 B 226.29 C 36 D 1584) -> A
ck("Q10", 4*(22/7)*9, 113.14285714285714, 1e-9)
# Q11 sector 90 deg r=14 (22/7): area = 1/4 * 22/7*196 = 154 (A 154 B 616 C 77 D 308) -> A
ck("Q11", 0.25*(22/7)*196, 154.0, 1e-9)
# Q12 arc 45 deg r=8 (22/7): length = 45/360*2*22/7*8 = (1/8)*(352/7) = 44/7 ≈ 6.2857 (A 6.29 B 12.57 C 3.14 D 22) -> A
ck("Q12", (45/360)*2*(22/7)*8, 44/7, 1e-9)
# Q13 area of circle d=14 (r=7, 22/7) = 154 (A 154 B 44 C 616 D 77) -> A
ck("Q13", (22/7)*49, 154.0, 1e-9)
# Q14 volume sphere r=3 (22/7) = 792/7 ≈ 113.14 (A 113.14 B 226.29 C 678.86 D 36) -> A
ck("Q14", (4/3)*(22/7)*27, 792/7, 1e-9)
# Q15 trapezium parallel 7,3 h=6: 30 (A 30 B 42 C 60 D 21) -> A
ck("Q15", 0.5*(7+3)*6, 30.0, 1e-9)

# ---------- theory questions ----------
# T1 circle r=10.5 (22/7): circ = 2*22/7*10.5 = 66; area = 22/7*110.25 = 346.5
ck("T1 circ", 2*(22/7)*10.5, 66.0, 1e-9)
ck("T1 area", (22/7)*10.5*10.5, 346.5, 1e-9)
# T2 cylinder r=7 h=20 (22/7): vol = 22/7*49*20 = 3080; TSA = 2*22/7*7*(7+20) = 44*27 = 1188
ck("T2 vol", (22/7)*49*20, 3080.0, 1e-9)
ck("T2 tsa", 2*(22/7)*7*(7+20), 1188.0, 1e-9)
# T3 cone r=7 h=6 (22/7): vol = (1/3)*22/7*49*6 = 308
ck("T3", (1/3)*(22/7)*49*6, 308.0, 1e-9)
# T4 sector 120 deg r=21 (22/7): area = (1/3)*22/7*441 = 462; arc = (1/3)*2*22/7*21 = 44
ck("T4 area", (120/360)*(22/7)*441, 462.0, 1e-9)
ck("T4 arc", (120/360)*2*(22/7)*21, 44.0, 1e-9)
# T5 triangle sides 13,14,15 (Heron): s=21; area = sqrt(21*8*7*6) = sqrt(7056) = 84
s = (13+14+15)/2
ck("T5 s", s, 21.0, 1e-9)
ck("T5 area", math.sqrt(s*(s-13)*(s-14)*(s-15)), 84.0, 1e-9)
# T6 sphere r=7 (22/7): surf = 4*22/7*49 = 616; vol = (4/3)*22/7*343 = 1437.33...
ck("T6 surf", 4*(22/7)*49, 616.0, 1e-9)
ck("T6 vol", (4/3)*(22/7)*343, 4*22*343/21, 1e-9)
# T7 cylinder r=3.5 h=... composite: cylinder r=7 h=10 + hemisphere r=7 (22/7): vol = 1540 + (2/3)*22/7*343 = 1540 + 733.33 = 2273.33
ck("T7 cyl", (22/7)*49*10, 1540.0, 1e-9)
ck("T7 hemi", (2/3)*(22/7)*343, 2*22*343/21, 1e-9)
ck("T7 total", 1540 + (2/3)*(22/7)*343, 1540 + 2*22*343/21, 1e-9)
# T8 square diagonal 10: side = 10/√2 = 5√2; area = 50
ck("T8 side", 10/math.sqrt(2), 5*math.sqrt(2), 1e-9)
ck("T8 area", (10/math.sqrt(2))**2, 50.0, 1e-9)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")