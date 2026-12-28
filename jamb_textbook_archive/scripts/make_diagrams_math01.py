"""Offline diagrams for Math 01 (Number Bases & Modular Arithmetic).
Saved to assets/ as PNG. No network, no PDF rendering, no image reading.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
ASSETS.mkdir(exist_ok=True)

NAVY, ORANGE, TEAL, RED = "#14213d", "#fca311", "#2a9d8f", "#d62828"

# ---------- 1. Place-value ladder for 325 base 7 ----------
fig, ax = plt.subplots(figsize=(7.2, 2.9), dpi=200)
ax.axis("off")
cols = [("7^2 = 49", 3, "3 x 49 = 147"),
        ("7^1 = 7", 2, "2 x 7 = 14"),
        ("7^0 = 1", 5, "5 x 1 = 5")]
xw, gap = 2.0, 0.35
total = 3 * xw + 2 * gap
x0 = -total / 2
for i, (pw, digit, prod) in enumerate(cols):
    x = x0 + i * (xw + gap)
    ax.add_patch(mpatches.FancyBboxPatch((x, 1.0), xw, 0.85,
                 boxstyle="round,pad=0.05", fc="#eef3fa", ec=NAVY, lw=1.4))
    ax.text(x + xw/2, 1.42, pw, ha="center", va="center", fontsize=11, color=NAVY, fontweight="bold")
    ax.add_patch(mpatches.FancyBboxPatch((x, 0.05), xw, 0.75,
                 boxstyle="round,pad=0.05", fc="#fff7e8", ec=ORANGE, lw=1.8))
    ax.text(x + xw/2, 0.42, str(digit), ha="center", va="center", fontsize=20,
            fontweight="bold", color="#b26a00")
    ax.text(x + xw/2, -0.45, prod, ha="center", va="center", fontsize=10.5, color="#333")
    if i < 2:
        ax.annotate("", xy=(x + xw + gap - 0.03, 0.42), xytext=(x + xw + 0.03, 0.42),
                    arrowprops=dict(arrowstyle="->", lw=1.6, color=TEAL))
ax.text(0, 2.35, r"Reading 325$_7$ place by place:  each digit $\times$ its power of 7",
        ha="center", fontsize=11.5, color=NAVY, fontweight="bold")
ax.text(0, -1.0, r"$325_7 = 3\times49 + 2\times7 + 5\times1 = 147 + 14 + 5 = 166_{10}$",
        ha="center", fontsize=12, color=RED, fontweight="bold")
ax.set_xlim(-4.2, 4.2); ax.set_ylim(-1.35, 2.7)
fig.tight_layout()
fig.savefig(ASSETS / "math_01_place_value.png", bbox_inches="tight")
plt.close(fig)

# ---------- 2. Mod-7 clock with addition cycle ----------
fig, ax = plt.subplots(figsize=(5.4, 5.4), dpi=200)
ax.set_aspect("equal"); ax.axis("off")
R = 2.2
import math
pts = {}
for k in range(7):
    ang = math.pi/2 - 2*math.pi*k/7   # 0 at top, clockwise
    pts[k] = (R*math.cos(ang), R*math.sin(ang))
ax.add_patch(plt.Circle((0, 0), R, fc="#fbfdff", ec=NAVY, lw=2))
for k in range(7):
    x, y = pts[k]
    ax.add_patch(plt.Circle((x, y), 0.34, fc="#eef3fa", ec=NAVY, lw=1.2))
    ax.text(x, y, str(k), ha="center", va="center", fontsize=15, fontweight="bold", color=NAVY)
# addition arrows: 5 + 6 = 11 = 4 (mod 7), highlight 3 hops
path = [5, 6, 0, 1, 2, 3, 4]
for a, b in zip(path[:-1], path[1:]):
    (x1, y1), (x2, y2) = pts[a], pts[b]
    dx, dy = x2-x1, y2-y1
    L = math.hypot(dx, dy)
    ax.annotate("", xy=(x2 - 0.36*dx/L, y2 - 0.36*dy/L),
                xytext=(x1 + 0.36*dx/L, y1 + 0.36*dy/L),
                arrowprops=dict(arrowstyle="->", lw=1.8, color=ORANGE,
                                connectionstyle="arc3,rad=0.18"))
ax.text(0, 0.25, r"$5 + 6 \equiv 4 \ \mathrm{mod}\ 7$", ha="center", fontsize=13, color=RED, fontweight="bold")
ax.text(0, -0.35, "clock arithmetic:", ha="center", fontsize=10, color="#555")
ax.text(0, -0.75, r"wrap around at 0", ha="center", fontsize=10, color="#555")
ax.set_xlim(-3, 3); ax.set_ylim(-3, 3)
fig.tight_layout()
fig.savefig(ASSETS / "math_01_mod_clock.png", bbox_inches="tight")
plt.close(fig)

# ---------- 3. Power cycle 3^n mod 7 (period 6) ----------
fig, ax = plt.subplots(figsize=(7.4, 3.4), dpi=200)
xs = list(range(0, 25))
ys = [pow(3, n, 7) for n in xs]
ax.plot(xs, ys, "-o", color=NAVY, lw=1.8, ms=5)
for n, y in zip(xs, ys):
    ax.annotate(str(y), (n, y), textcoords="offset points", xytext=(0, 8),
                ha="center", fontsize=8.5, color=RED)
# highlight one period 0..5 and the landing point n=22 (=16*6? no: 100 -> use n mod 6)
ax.axvspan(-0.4, 5.4, color=ORANGE, alpha=0.15)
ax.text(2.5, 6.35, "one full period (6 terms)", ha="center", fontsize=9.5, color="#b26a00")
ax.axvline(100 % 24 if False else 4, color=TEAL, ls="--", lw=1.4)
# second period highlight 6..11
ax.axvspan(5.6, 11.4, color=TEAL, alpha=0.12)
ax.text(8.5, 6.35, "period repeats", ha="center", fontsize=9.5, color=TEAL)
# mark n = 4 (same slot as n = 100 because 100 mod 6 = 4)
ax.scatter([4, 10, 16, 22], [pow(3, k, 7) for k in (4, 10, 16, 22)], s=90,
           facecolors="none", edgecolors=RED, lw=2, zorder=5)
ax.set_xticks(xs[::2])
ax.set_yticks(range(0, 7))
ax.set_xlabel(r"exponent $n$", fontsize=11)
ax.set_ylabel(r"$3^n \ \mathrm{mod}\ 7$", fontsize=11)
ax.set_title(r"Cycle of $3^n$ (mod 7):  period 6,  so  $3^{100} \equiv 3^{100 \ \mathrm{mod}\ 6} = 3^4 \equiv 4$",
             fontsize=11.5, color=NAVY)
ax.set_ylim(-0.5, 7)
ax.grid(axis="y", alpha=0.3)
fig.tight_layout()
fig.savefig(ASSETS / "math_01_power_cycle.png", bbox_inches="tight")
plt.close(fig)

print("diagrams saved:", sorted(p.name for p in ASSETS.glob("math_01_*.png")))
