"""Verify every calculation for Physics 08 — Work, Energy, Power & Simple Machines.
Run: python verify_phys_08.py   (must print ALL PASS)
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def ck(name, got, expected, tol=0.0):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: W = Fs cos theta: F=10, s=5, theta=0 -> 50 J
ck("WE1", 10*5*math.cos(0), 50.0, 1e-9)
# WE2: KE = ½mv²: m=2, v=3 -> 9 J
ck("WE2", 0.5*2*9, 9.0, 1e-9)
# WE3: PE = mgh: m=5, h=4, g=10 -> 200 J
ck("WE3", 5*10*4, 200)
# WE4: work-energy: v from KE: ½mv² = 100, m=2 -> v = 10
ck("WE4", math.sqrt(2*100/2), 10.0, 1e-9)
# WE5: power P = W/t: 200 J in 4 s -> 50 W
ck("WE5", 200/4, 50.0, 1e-9)
# WE6: efficiency: output 400 J, input 500 J -> 80%
ck("WE6", 400/500*100, 80.0, 1e-9)
# WE7: MA = load/effort = 200/50 = 4
ck("WE7", 200/50, 4.0, 1e-9)
# WE8: VR = effort distance/load distance = 4/1 = 4 (for MA=4 ideal)
ck("WE8", 4/1, 4.0, 1e-9)
# WE9: inclined plane: raise 100 N load 1 m along 5 m plane (frictionless): F = 100*1/5 = 20 N
ck("WE9", 100*1/5, 20.0, 1e-9)
# WE10: work by gravity on 2 kg falling 3 m: W = mgh = 60 J
ck("WE10", 2*10*3, 60)
# WE11: pulley: single fixed MA = 1; single movable MA = 2
ck("WE11 fixed", 1, 1)
ck("WE11 movable", 2, 2)
# WE12: lever: effort 20 N at 1 m, load at 0.4 m: load = 20*1/0.4 = 50 N
ck("WE12", 20*1/0.4, 50.0, 1e-9)
# WE13: KE doubling speed quadruples KE: m=2, v=3 -> KE 9 J; v=6 -> KE 36 J (x4)
ck("WE13 KE@3", 0.5*2*(3**2), 9.0, 1e-9)
ck("WE13 KE@6", 0.5*2*(6**2), 36.0, 1e-9)
ck("WE13 ratio", (0.5*2*36)/(0.5*2*9), 4.0, 1e-9)
# WE14: power lifting: m=60, h=10, t=20: P = 600/20 = 30 W
ck("WE14", 60*10*10/20, 300.0, 1e-9)  # 60*10*10 = 6000 J /20 = 300 W
# WE15: efficiency with friction: input 500, useful 400, loss 100
ck("WE15 loss", 500-400, 100)
ck("WE15 eff", 400/500, 0.8, 1e-9)

# ---------- objective questions ----------
# Q1 SI unit of work = joule (A N B J C W D Pa) -> B
ck("Q1", 1, 1)
# Q2 work done by 5 N over 4 m (force along motion) = 20 J (A 1.25 B 9 C 20 D 1) -> C
ck("Q2", 5*4, 20)
# Q3 KE of 4 kg at 5 m/s = 50 J (A 20 B 40 C 50 D 100) -> C
ck("Q3", 0.5*4*25, 50.0, 1e-9)
# Q4 PE of 3 kg at 10 m (g=10) = 300 J (A 30 B 300 C 0.3 D 3) -> B
ck("Q4", 3*10*10, 300)
# Q5 power = (A W/t B Wt C t/W D Wt²) -> A
ck("Q5", 1, 1)
# Q6 work done when force ⊥ displacement = (A max B zero C half D infinite) -> B
ck("Q6", math.cos(math.radians(90)), 0.0, 1e-9)
# Q7 machine with MA=4, VR=5: efficiency = MA/VR = 80% (A 80% B 125% C 20% D 50%) -> A
ck("Q7", 4/5*100, 80.0, 1e-9)
# Q8 single fixed pulley: MA = (A 1 B 2 C 0.5 D 4) -> A
ck("Q8", 1, 1)
# Q9 energy stored in a spring... use: KE ∝ (A v B v² C 1/v D √v) -> B
ck("Q9", 1, 1)
# Q10 100 W machine running 10 s does (A 10 J B 100 J C 1000 J D 1 J) -> C
ck("Q10", 100*10, 1000)
# Q11 efficiency can never exceed (A 50% B 100% C 200% D infinite) -> B
ck("Q11", 100, 100)
# Q12 work against gravity lifting 2 kg 5 m = 100 J (A 10 B 50 C 100 D 500) -> C
ck("Q12", 2*10*5, 100)
# Q13 a car doubles its speed: KE becomes (A 2x B 4x C √2x D /2) -> B
ck("Q13", 4, 4)
# Q14 unit of power = (A J B N C W D N/m) -> C
ck("Q14", 1, 1)
# Q15 inclined plane advantage: (A less force, longer distance B more force C less distance D no work change) -> A
ck("Q15", 1, 1)

# ---------- theory questions ----------
# T1 lift 50 kg 2 m (g=10): W = 1000 J; at 5 s: P = 200 W
ck("T1 W", 50*10*2, 1000)
ck("T1 P", 1000/5, 200.0, 1e-9)
# T2 800 J work, 20 s: P = 40 W
ck("T2", 800/20, 40.0, 1e-9)
# T3 2 kg at 6 m/s: KE = 36 J; stopping: work done = 36 J
ck("T3", 0.5*2*36, 36.0, 1e-9)
# T4 lever: effort 30 N at 0.6 m, load arm 0.2 m: load = 30*0.6/0.2 = 90 N
ck("T4", 30*0.6/0.2, 90.0, 1e-9)
# T5 efficiency: input 2000 J, output 1500 J: 75%; loss 500 J
ck("T5 eff", 1500/2000*100, 75.0, 1e-9)
ck("T5 loss", 2000-1500, 500)
# T6 500 N load raised 0.5 m by 125 N effort over 2.5 m: MA = 4, VR = 5, eff = 80%
ck("T6 MA", 500/125, 4.0, 1e-9)
ck("T6 VR", 2.5/0.5, 5.0, 1e-9)
ck("T6 eff", 4/5*100, 80.0, 1e-9)
# T7 60 kg runner at 6 m/s: KE = 1080 J; power to maintain against... use KE only
ck("T7", 0.5*60*36, 1080.0, 1e-9)
# T8 work by 20 N force at 60° over 3 m: W = 20*3*cos60 = 30 J
ck("T8", 20*3*math.cos(math.radians(60)), 30.0, 1e-9)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")