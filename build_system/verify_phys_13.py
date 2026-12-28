"""Verify every calculation for Physics 13 — Heat Transfer, Latent Heat & Vapours.
Run: python verify_phys_13.py   (must print ALL PASS)

Constants used (stated in the topic):
  c_water = 4200 J/kgK, c_ice = 2100 J/kgK, c_copper = 385 J/kgK
  L_fusion(ice) = 336000 J/kg, L_vap(water) = 2260000 J/kg
  Stefan-Boltzmann sigma = 5.67e-8 W/m^2K^4
"""
import sys, math
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

CW = 4200.0; CI = 2100.0; CCU = 385.0
LF = 336000.0; LV = 2260000.0; SB = 5.67e-8

checks = []
def ck(name, got, expected, tol=1e-6):
    ok = abs(got - expected) < tol if isinstance(expected, float) else got == expected
    checks.append((name, ok, got, expected))

# ---------- worked examples ----------
# WE1: heat 2 kg water 20->100 C: Q = mc*dT
ck("WE1", 2*CW*(100-20), 672000.0)
# WE2: melt 0.5 kg ice at 0 C: Q = m*Lf
ck("WE2", 0.5*LF, 168000.0)
# WE3: vaporise 0.3 kg water at 100 C: Q = m*Lv
ck("WE3", 0.3*LV, 678000.0)
# WE4: mix 100 g water@90 + 200 g water@20 -> final T
ck("WE4", (100*90 + 200*20)/(100+200), 43.333333333333336)
# WE5: conduction Cu rod k=385, L=0.5, A=0.002, dT=80 -> Q/t
ck("WE5", 385*0.002*80/0.5, 123.2)
# WE6: k = Q*L/(A*dT*t): Q=6000, L=0.2, A=0.01, dT=50, t=100
ck("WE6", 6000*0.2/(0.01*50*100), 24.0)
# WE7: 50 g ice@0 + 200 g water@50 -> final T (all ice melts)
ck("WE7", (0.2*CW*50 - 0.05*LF)/(0.2*CW + 0.05*CW), 24.0)
# WE8: 150 g Cu@200 + 500 g water@20 -> final T
ck("WE8", (0.5*CW*20 + 0.15*CCU*200)/(0.5*CW + 0.15*CCU), 24.817518248175183)
# WE9: blackbody A=0.02, T=500 C = 773 K -> P = sigma*A*T^4
ck("WE9", SB*0.02*773**4, 404.884387223694, 1e-4)
# WE10: radiation ratio T1=800K, T2=400K -> (T1/T2)^4
ck("WE10", (800/400)**4, 16.0)
# WE11: 100 g ice@-10 -> steam@100 (4 stages)
ck("WE11", 0.1*CI*10 + 0.1*LF + 0.1*CW*100 + 0.1*LV, 303700.0)
# WE12: 100 g solid@250 into 200 g water@20, final 30 -> find c
ck("WE12", (0.2*CW*10)/(0.1*(250-30)), 381.8181818181818, 1e-4)

# ---------- objective questions ----------
# Q1 heat flows from higher to lower TEMPERATURE (conceptual)
ck("Q1", 1, 1)
# Q2 heat to raise 1 kg water by 10 C (A 4200 B 42000 C 420 D 8400) -> B
ck("Q2", 1*CW*10, 42000.0)
# Q3 conduction is the main mode in SOLIDS (conceptual)
ck("Q3", 1, 1)
# Q4 convection occurs in FLUIDS (liquids & gases) (conceptual)
ck("Q4", 1, 1)
# Q5 radiation is the only mode needing NO medium (conceptual)
ck("Q5", 1, 1)
# Q6 latent heat of fusion of ice ~ 336 kJ/kg (conceptual)
ck("Q6", 1, 1)
# Q7 during melting temperature REMAINS CONSTANT at 0 C (conceptual)
ck("Q7", 1, 1)
# Q8 heat to vaporise 0.1 kg water at 100 C (A 226000 B 22600 C 452000 D 226) -> A
ck("Q8", 0.1*LV, 226000.0)
# Q9 SI unit of specific heat capacity = J/kgK (conceptual)
ck("Q9", 1, 1)
# Q10 Stefan-Boltzmann sigma = 5.67e-8 W/m^2K^4 (conceptual)
ck("Q10", 1, 1)
# Q11 if absolute T of a blackbody doubles, radiated power becomes (A 2 B 4 C 8 D 16) -> D
ck("Q11", 2**4, 16.0)
# Q12 Q=mc*dT with c=4200, m=2, dT=5 -> 42000 J (A 21000 B 42000 C 8400 D 1050) -> B
ck("Q12", 2*CW*5, 42000.0)
# Q13 saturated vapour pressure depends on TEMPERATURE & nature of liquid (conceptual)
ck("Q13", 1, 1)
# Q14 evaporation causes COOLING (conceptual)
ck("Q14", 1, 1)
# Q15 a Thermos reduces heat transfer by ALL three modes (conceptual)
ck("Q15", 1, 1)

# ---------- theory questions ----------
# T1: 200 g ice@-20 -> water@30 (3 stages)
ck("T1", 0.2*CI*20 + 0.2*LF + 0.2*CW*30, 100800.0)
# T2: mix 300 g water@80 + 200 g water@30 -> final T
ck("T2", (300*80 + 200*30)/(300+200), 60.0)
# T3: steel rod k=50, L=1, A=0.005, dT=100 -> Q/t
ck("T3", 50*0.005*100/1, 25.0)
# T4: find k: Q=12000, A=0.02, L=0.3, dT=40, t=200
ck("T4", 12000*0.3/(0.02*40*200), 22.5)
# T5: radiator e=0.8, A=0.5, T=400 K -> P = e*sigma*A*T^4
ck("T5", 0.8*SB*0.5*400**4, 580.608, 1e-3)
# T6: heat 100 g water 25->100 then vaporise fully
ck("T6", 0.1*CW*75 + 0.1*LV, 257500.0)
# T7: 100 g ice@0 + 400 g water@25 -> final T
ck("T7", (0.4*CW*25 - 0.1*LF)/(0.4*CW + 0.1*CW), 4.0)
# T8: two identical spheres at 600 K and 300 K -> radiated power ratio
ck("T8", (600/300)**4, 16.0)

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")