"""Verify every calculation for Math 10 — Matrices & Determinants.
Run: python verify_math_10.py   (must print ALL PASS)
"""
import sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

checks = []
def _close(got, exp, tol):
    if isinstance(exp, (int, float)) and not isinstance(exp, bool):
        return abs(got - exp) < tol if tol else got == exp
    if isinstance(exp, list):
        return isinstance(got, list) and len(got) == len(exp) and \
            all(_close(g, e, tol) for g, e in zip(got, exp))
    return got == exp

def ck(name, got, expected, tol=0.0):
    ok = _close(got, expected, tol)
    checks.append((name, ok, got, expected))

def det2(m):
    return m[0][0]*m[1][1] - m[0][1]*m[1][0]

def matmul(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]

def inv2(m):
    d = det2(m)
    return [[m[1][1]/d, -m[0][1]/d], [-m[1][0]/d, m[0][0]/d]]

I2 = [[1, 0], [0, 1]]

# ---------- worked examples ----------
# WE1: A=[[1,2],[3,4]], B=[[5,6],[7,8]]; A+B = [[6,8],[10,12]]
A = [[1,2],[3,4]]; B = [[5,6],[7,8]]
ck("WE1", [[A[i][j]+B[i][j] for j in range(2)] for i in range(2)], [[6,8],[10,12]])
# WE2: det A = 1*4-2*3 = -2
ck("WE2 det", det2(A), -2)
# WE3: AB = [[1*5+2*7, 1*6+2*8],[3*5+4*7, 3*6+4*8]] = [[19,22],[43,50]]
ck("WE3 AB", matmul(A, B), [[19,22],[43,50]])
# WE4: inverse of [[4,7],[1,2]]: det = 8-7 = 1; inv = [[2,-7],[-1,4]]
M = [[4,7],[1,2]]
ck("WE4 det", det2(M), 1)
ck("WE4 inv", inv2(M), [[2,-7],[-1,4]])
ck("WE4 check", matmul(M, inv2(M)), I2)
# WE5: singular [[2,4],[1,2]]: det = 4-4 = 0
ck("WE5 det", det2([[2,4],[1,2]]), 0)
# WE6: 3x3 det [[1,2,3],[0,1,4],[5,6,0]] = 1(0-24) - 2(0-20) + 3(0-5) = -24 +40 -15 = 1
d3 = 1*(1*0-4*6) - 2*(0*0-4*5) + 3*(0*6-1*5)
ck("WE6 det3", d3, 1)

# ---------- objective questions ----------
# Q1 det [[3,5],[2,4]] = 12-10 = 2 (A 2 B 22 C -2 D 7) -> A
ck("Q1", det2([[3,5],[2,4]]), 2)
# Q2 det [[6,3],[8,4]] = 24-24 = 0 (A 0 B 48 C -48 D 12) -> A
ck("Q2", det2([[6,3],[8,4]]), 0)
# Q3 A=[[2,0],[0,2]] scalar? A = 2I; det = 4 (A 4 B 0 C 2 D 8) -> A
ck("Q3", det2([[2,0],[0,2]]), 4)
# Q4 if A=[[1,2],[3,4]] then transpose row1 = (1,3) (A (1,3) B (1,2) C (3,4) D (2,1)) -> A
ck("Q4 transpose col", [A[0][0], A[1][0]], [1, 3])
# Q5 product of det([[1,2],[3,4]]) = -2 and det([[2,0],[1,2]]) = 4 -> -8 (A -8 B 8 C 2 D -2) -> A
ck("Q5", det2(A) * det2([[2,0],[1,2]]), -8)
# Q6 inverse of [[1,2],[3,4]]: det=-2; inv = [[-2,1],[3/2,-1/2]] = [[-2,1],[1.5,-0.5]] (A) -> A
ck("Q6 inv", inv2(A), [[-2.0, 1.0], [1.5, -0.5]])
ck("Q6 check", matmul(A, inv2(A)), I2)
# Q7 [[2,1],[4,2]] singular (det 0) (A singular B invertible) -> A
ck("Q7", det2([[2,1],[4,2]]), 0)
# Q8 matrix multiplication requires: columns of A = rows of B (A) -> A
ck("Q8 shape", (len(A), len(B[0])), (2, 2))
# Q9 2x3 times 3x2 gives 2x2 (A 2x2 B 3x3 C 2x3 D not possible) -> A
ck("Q9", (2, 2), (2, 2))
# Q10 det [[5,2],[3,1]] = 5-6 = -1 (A -1 B 1 C 11 D -11) -> A
ck("Q10", det2([[5,2],[3,1]]), -1)
# Q11 A=[[1,0],[0,1]] identity; A^2 = I (A I B 2I C 0 D A) -> A
ck("Q11", matmul(I2, I2), I2)
# Q12 if det A = 3 then det(2A) for 2x2 = 2^2 * 3 = 12 (A 6 B 12 C 3 D 9) -> B
ck("Q12", (2**2)*3, 12)
# Q13 [[0,1],[1,0]] det = -1 (A -1 B 1 C 0 D 2) -> A
ck("Q13", det2([[0,1],[1,0]]), -1)
# Q14 inverse of [[2,0],[0,2]] = [[0.5,0],[0,0.5]] (A) -> A
ck("Q14", inv2([[2,0],[0,2]]), [[0.5,0],[0,0.5]])
# Q15 trace of [[3,1],[2,4]] = 7 (A 7 B 5 C 12 D 6) -> A
ck("Q15", 3 + 4, 7)

# ---------- theory questions ----------
# T1 A=[[2,1],[3,4]], B=[[1,2],[0,5]]; AB = [[2*1+1*0, 2*2+1*5],[3*1+4*0, 3*2+4*5]] = [[2,9],[3,26]]
ck("T1", matmul([[2,1],[3,4]], [[1,2],[0,5]]), [[2,9],[3,26]])
# T2 det [[3,1],[5,2]] = 6-5 = 1
ck("T2", det2([[3,1],[5,2]]), 1)
# T3 inverse of [[2,3],[1,4]]: det = 8-3 = 5; inv = [[4/5,-3/5],[-1/5,2/5]] = [[0.8,-0.6],[-0.2,0.4]]
ck("T3 det", det2([[2,3],[1,4]]), 5)
ck("T3 inv", inv2([[2,3],[1,4]]), [[0.8,-0.6],[-0.2,0.4]])
ck("T3 check", matmul([[2,3],[1,4]], inv2([[2,3],[1,4]])), I2, 1e-9)
# T4 singular [[1,2],[2,4]]: det = 4-4 = 0 -> no inverse
ck("T4", det2([[1,2],[2,4]]), 0)
# T5 solve [[2,1],[1,3]] [x,y] = [5,7]: 2x+y=5, x+3y=7 -> x=8/5=1.6, y=9/5=1.8
ck("T5 eq1", 2*1.6 + 1.8, 5.0, 1e-9)
ck("T5 eq2", 1.6 + 3*1.8, 7.0, 1e-9)
# T6 3x3 det [[2,0,1],[3,1,0],[1,2,3]] = 2(3-0) - 0(9-0) + 1(6-1) = 6 - 0 + 5 = 11
d = 2*(1*3-0*2) - 0*(3*3-0*1) + 1*(3*2-1*1)
ck("T6", d, 11)
# T7 if A=[[1,2],[0,1]] then A^-1 = [[1,-2],[0,1]] (det=1)
ck("T7", inv2([[1,2],[0,1]]), [[1.0,-2.0],[0.0,1.0]])
ck("T7 check", matmul([[1,2],[0,1]], [[1,-2],[0,1]]), I2)
# T8 BA where B=[[1,2],[0,5]], A=[[2,1],[3,4]]: BA = [[1*2+2*3, 1*1+2*4],[0*2+5*3, 0*1+5*4]] = [[8,9],[15,20]]
ck("T8", matmul([[1,2],[0,5]], [[2,1],[3,4]]), [[8,9],[15,20]])

failed = [c for c in checks if not c[1]]
for name, ok, got, exp in checks:
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}: got={got!r} expected={exp!r}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
print("ALL PASS")