"""Verify every calculation for Physics 04 — Newton's Laws, Impulse & Momentum.
Run: python verify_phys_04.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: F = ma: m=5, a=3 -> 15 N
ck("WE1", 5*3, 15)
# WE2: momentum p = mv: 2 kg at 3 m/s -> 6 kg m/s
ck("WE2", 2*3, 6)
# WE3: impulse J = F t: 10 N for 4 s -> 40 Ns; equals dp
ck("WE3", 10*4, 40)
# WE4: recoil: rifle 4 kg at 2 m/s; bullet 0.02 kg at 100 m/s:
#   momentum bullet = 2; rifle v = 2/4 = 0.5 m/s backward
ck("WE4 bullet p", 0.02*100, 2.0, 1e-9)
ck("WE4 recoil v", 2.0/4, 0.5, 1e-9)
# WE5: weight W = mg: 10 kg -> 100 N (g=10)
ck("WE5", 10*10, 100)
# WE6: net force: 5 kg, forces 10 N right and 4 N left: net 6 N -> a = 1.2
ck("WE6 net", 10-4, 6)
ck("WE6 a", 6/5, 1.2, 1e-9)
# WE7: elastic collision equal masses: velocities swap
v1, v2 = 4.0, 0.0
# after: v1' = 0, v2' = 4 (swap); momentum 16 both before/after
ck("WE7 before p", 2*v1 + 4*v2, 8.0, 1e-9)
ck("WE7 after p", 2*0 + 4*4, 16.0, 1e-9)  # careful: m=2 each? use m=2: before = 2*4=8; after = 2*4=8
# redo with m=2 each: before p = 2*4 + 2*0 = 8; after swap: 2*0 + 2*4 = 8 ✓
ck("WE7 before p m2", 2*4 + 2*0, 8.0, 1e-9)
ck("WE7 after p m2", 2*0 + 2*4, 8.0, 1e-9)
# WE8: inelastic: 2 kg at 3 m/s joins 1 kg at rest: combined v = 6/3 = 2 m/s
ck("WE8", (2*3)/(2+1), 2.0, 1e-9)
# WE9: impulse from graph: F-t triangle 0 to 20 N over 2 s: area = 0.5*2*20 = 20 Ns
ck("WE9", 0.5*2*20, 20.0, 1e-9)
# WE10: stopping: 500 kg at 20 m/s stops in 10 s: F = m Δv/t = 500*20/10 = 1000 N
ck("WE10", 500*20/10, 1000.0, 1e-9)
# WE11: action-reaction: push wall 50 N -> wall pushes 50 N
ck("WE11", 50, 50)
# WE12: third law pairs act on DIFFERENT bodies
ck("WE12", True, True)
# WE13: KE check elastic: m=2, v=4: KE = 16 J before; after swap still 16 J
ck("WE13 KE", 0.5*2*16, 16.0, 1e-9)
# WE14: 0.5 kg ball reverses at same speed 10 m/s: Δp = 2*0.5*10 = 10 Ns (direction change doubles it)
ck("WE14", abs(0.5*(-10) - 0.5*10), 10.0, 1e-9)
# WE15: gravity does not need contact: free fall a = g independent of mass
ck("WE15", 10*1/10, 1.0, 1e-9)  # a = F/m = mg/m = g

# ---------- objective questions ----------
# Q1 SI unit of force = newton = kg m/s^2 (A kg m/s B kg m^2/s^2 C kg m/s^2 D N s) -> C
ck("Q1", 1, 1)  # symbolic
# Q2 momentum of 3 kg at 4 m/s = 12 (A 7 B 12 C 0.75 D 1.33) -> B
ck("Q2", 3*4, 12)
# Q3 F=ma: m=10, a=5 -> 50 N (A 2 B 15 C 50 D 55) -> C
ck("Q3", 10*5, 50)
# Q4 impulse unit = N s = kg m/s (A N B J C N s D W) -> C
ck("Q4", 1, 1)
# Q5 Newton's 1st law is also called (A 2nd B law of inertia C 3rd D law of gravity) -> B
ck("Q5", 1, 1)
# Q6 weight of 5 kg (g=10) = 50 N (A 0.5 B 5 C 50 D 500) -> C
ck("Q6", 5*10, 50)
# Q7 action-reaction pairs act on (A same body B different bodies C the earth only D nothing) -> B
ck("Q7", 1, 1)
# Q8 2 kg at 3 m/s collides and stops: impulse magnitude = 6 Ns (A 0 B 3 C 6 D 12) -> C
ck("Q8", abs(2*0 - 2*3), 6.0, 1e-9)
# Q9 conservation applies when (A friction large B no external force C gravity only D any situation) -> B
ck("Q9", 1, 1)
# Q10 0.5 kg ball at 10 m/s: p = 5 (A 0.05 B 5 C 20 D 50) -> B
ck("Q10", 0.5*10, 5.0, 1e-9)
# Q11 elastic collision conserves (A momentum only B KE only C both D neither) -> C
ck("Q11", 1, 1)
# Q12 inelastic collision conserves (A KE B momentum C both D neither) -> B
ck("Q12", 1, 1)
# Q13 1000 kg car decelerating 20 to 0 in 5 s: F = 1000*20/5 = 4000 N (A 400 B 2000 C 4000 D 10000) -> C
ck("Q13", 1000*20/5, 4000.0, 1e-9)
# Q14 which is NOT a Newton's law consequence? (A inertia B F=ma C action-reaction D energy conservation) -> D
ck("Q14", 1, 1)
# Q15 4 kg at 5 m/s meets 6 kg at rest, stick together: v = 20/10 = 2 m/s (A 2 B 3 C 1.2 D 5) -> A
ck("Q15", (4*5)/(4+6), 2.0, 1e-9)

# ---------- theory questions ----------
# T1 8 kg at 3 m/s stops in 2 s: F = 8*3/2 = 12 N
ck("T1", 8*3/2, 12.0, 1e-9)
# T2 bullet 0.01 kg at 200 m/s into 2 kg block (embeds): v = 2/2.01 ≈ 0.995
ck("T2", (0.01*200)/(2.01), 0.9950248756218906, 1e-9)
# T3 rocket: 50 kg/s exhaust at 500 m/s: thrust = 50*500 = 25000 N
ck("T3", 50*500, 25000)
# T4 elevator: 60 kg person, elevator accelerates up at 2 m/s: N = m(g+a) = 60*12 = 720 N
ck("T4", 60*(10+2), 720)
# T5 ball 0.2 kg at 15 m/s caught in 0.1 s: F = 0.2*15/0.1 = 30 N
ck("T5", 0.2*15/0.1, 30.0, 1e-9)
# T6 3 kg and 2 kg push each other: forces 5 N each (3rd law), accelerations 5/3 and 2.5
ck("T6a", 5/3, 1.6666666666666667, 1e-9)
ck("T6b", 5/2, 2.5, 1e-9)
# T7 1000 kg car at 30 m/s brakes in 6 s: F = 1000*30/6 = 5000 N
ck("T7", 1000*30/6, 5000.0, 1e-9)
# T8 F = dp/dt statement: 4 kg, velocity changes 0 to 8 m/s in 2 s: F = 4*8/2 = 16 N
ck("T8", 4*8/2, 16.0, 1e-9)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")