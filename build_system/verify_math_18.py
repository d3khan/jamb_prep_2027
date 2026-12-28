"""Verify every calculation for Math 18 — Bearings & Angles of Elevation/Depression.
Run: python verify_math_18.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: back bearing of 045 = 225; of 225 = 045
ck("WE1a", (45 + 180) % 360, 225)
ck("WE1b", (225 + 180) % 360, 45)
# WE2: elevation 30, distance 50: h = 50 tan30
ck("WE2", 50 * math.tan(math.radians(30)), 28.867513459481287, 1e-9)
# WE3: 3-4-5 style: elevation 45, distance 20 -> h = 20
ck("WE3", 20 * math.tan(math.radians(45)), 20.0, 1e-9)
# WE4: bearing N 60 E -> true bearing 060
ck("WE4", 60, 60)
# WE5: S 30 W -> true bearing 180+30 = 210
ck("WE5", 180 + 30, 210)
# WE6: depression 60 from top, horizontal 10 -> height = 10 tan60 = 17.32
ck("WE6", 10 * math.tan(math.radians(60)), 17.32050807568877, 1e-9)
# WE7: 5-12-13: h=12, d=5 -> tan angle = 12/5 -> angle = 67.38
ck("WE7", math.degrees(math.atan(12/5)), 67.38013505109077, 1e-9)
# WE8: compass difference: N to E = 90; bearing 045 to 315 difference = 90 (315-45=270 reflex; smaller = 90)
ck("WE8", min(abs(315 - 45), 360 - abs(315 - 45)), 90)
# WE9: ship legs: 30 km east then 40 km north -> displacement 50, bearing 053.13? tan = 30/40 -> angle from north = atan(30/40)=36.87 -> bearing 036.87? 
#   Careful: from start, east 30 then north 40: final position (30, 40) with x=east, y=north. Bearing = atan(east/north) = atan(30/40) = 36.87 -> 037 (1dp)
ck("WE9 disp", math.hypot(30, 40), 50.0, 1e-9)
ck("WE9 bearing", math.degrees(math.atan(30/40)), 36.86989764584402, 1e-9)

# ---------- objective questions ----------
# Q1 back bearing of 120 = 300 (A 300 B 060 C 240 D 120) -> A
ck("Q1", (120 + 180) % 360, 300)
# Q2 N 45 E = bearing 045 (A 045 B 135 C 225 D 315) -> A
ck("Q2", 45, 45)
# Q3 S 20 W = bearing 200 (A 160 B 200 C 340 D 020) -> B
ck("Q3", 180 + 20, 200)
# Q4 elevation 45, dist 30 -> h = 30 (A 30 B 15 C 42.4 D 60) -> A
ck("Q4", 30 * math.tan(math.radians(45)), 30.0, 1e-9)
# Q5 angle of depression from top equals angle of elevation from foot (alternate) -> equal (A) -> A
ck("Q5", True, True)
# Q6 bearing 090 is (A East B South C West D North) -> A
ck("Q6", 90, 90)
# Q7 h=20, d=20tan60 = 34.64 (A 34.64 B 20 C 40 D 11.55) -> A
ck("Q7", 20 * math.tan(math.radians(60)), 34.64101615137754, 1e-9)
# Q8 back bearing of 315 = 135 (A 135 B 225 C 045 D 315) -> A
ck("Q8", (315 + 180) % 360, 135)
# Q9 5-12-13: d=12, h=5 -> elevation = atan(5/12) = 22.62 (A 22.62 B 67.38 C 26.57 D 45) -> A
ck("Q9", math.degrees(math.atan(5/12)), 22.61986494890925, 1e-9)
# Q10 N 70 E = bearing 070 (A 070 B 110 C 250 D 290) -> A
ck("Q10", 70, 70)
# Q11 elevation 60, h=30 -> d = 30/tan60 = 17.32 (A 17.32 B 51.96 C 30 D 60) -> A
ck("Q11", 30 / math.tan(math.radians(60)), 17.32050807568877, 1e-9)
# Q12 bearing 270 is (A West B East C North D South) -> A
ck("Q12", 270, 270)
# Q13 3-4-5: h=3, d=4 -> elevation = atan(3/4) = 36.87 (A 36.87 B 53.13 C 45 D 30) -> A
ck("Q13", math.degrees(math.atan(3/4)), 36.86989764584402, 1e-9)
# Q14 depression 30 from 50 m high... top of cliff, boat depression 30, height 30 -> distance = 30/tan30 = 51.96 (A 51.96 B 30 C 17.32 D 103.92) -> A
ck("Q14", 30 / math.tan(math.radians(30)), 51.96152422706632, 1e-9)
# Q15 difference between bearings 045 and 135 = 90 (A 90 B 45 C 180 D 135) -> A
ck("Q15", 135 - 45, 90)

# ---------- theory questions ----------
# T1 ship 30 km east then 40 km north: displacement 50, bearing 037 (1dp)
ck("T1 disp", math.hypot(30, 40), 50.0, 1e-9)
ck("T1 bearing", round(math.degrees(math.atan(30/40)), 1), 36.9, 1e-9)
# T2 tower: elevation 60 from 40 m -> h = 40 tan60 = 69.28
ck("T2", 40 * math.tan(math.radians(60)), 69.28203230275509, 1e-9)
# T3 back bearing of 087 = 267
ck("T3", (87 + 180) % 360, 267)
# T4 ladder 20 m at 60 to ground -> top height = 20 sin60 = 17.32
ck("T4", 20 * math.sin(math.radians(60)), 17.32050807568877, 1e-9)
# T5 bearing S 40 E -> 140; distance walked... N 60 E to S 30 W: angle between = 180 - (60+30)? 
#   N60E bearing 060; S30W bearing 210; difference = 150
ck("T5a", 180 - 40, 140)
ck("T5b", abs(210 - 60), 150)
# T6 sine rule navigation: A to B bearing 060 for 10 km; then B to C bearing 150 for 10 km; find AC: angle at B between BA (bearing 240) and BC (150) = 90 -> AC = 10√2 = 14.14
ck("T6", 10 * math.sqrt(2), 14.142135623730951, 1e-9)
# T7 river width: bearings from two points... elevation 45 from near bank, 30 from far bank 20 m further: 
#   h = d tan45 = d; h = (d+20) tan30 -> d = (d+20)/√3 -> d√3 = d + 20 -> d(√3-1) = 20 -> d = 20/(√3-1) = 27.32
d = 20 / (math.sqrt(3) - 1)
ck("T7", d, 27.32050807568877, 1e-9)
ck("T7 check", (d + 20) * math.tan(math.radians(30)), d * math.tan(math.radians(45)), 1e-9)
# T8 two points on a cliff: elevation 30 at 100 m, 45 at 60 m... heights: 100 tan30 = 57.74; 60 tan45 = 60 -> not equal; adjust: use 45 at 60 and 30 at 60√3... 
#   simpler T8: from a point 50 m from a building foot, elevation 45; from 50 m further, elevation... 
#   Use: elevation 60 at distance d, elevation 30 at distance d + 40: d tan60 = (d+40) tan30 -> d√3 = (d+40)/√3 -> 3d = d + 40 -> d = 20; h = 20√3 = 34.64
d2 = 40 / (3 - 1)
ck("T8 d", d2, 20.0, 1e-9)
ck("T8 h", d2 * math.sqrt(3), 34.64101615137754, 1e-9)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")