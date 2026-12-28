"""Dark-themed diagrams for MATH 01: Number Bases & Modular Arithmetic."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ASSETS = Path(__file__).resolve().parent.parent / "assets"
BG = "#0b0f17"; PANEL = "#0e1626"; BLUE = "#38bdf8"; BLUE2 = "#3b82f6"
TXT = "#dbe4f0"; MUT = "#64748b"; GREEN = "#4ade80"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": TXT})

# ---------- Diagram 1: binary place-value expansion ----------
bits = "110101"
n = len(bits)
fig, ax = plt.subplots(figsize=(7.4, 2.7), dpi=200)
fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
ax.set_xlim(0, n); ax.set_ylim(-1.6, 2.2); ax.axis("off")
vals = [2 ** (n - 1 - i) for i in range(n)]
for i, (b, v) in enumerate(zip(bits, vals)):
    x = i + 0.5
    on = b == "1"
    ax.add_patch(plt.Rectangle((x - 0.42, 0.55), 0.84, 0.9,
                 facecolor="#12233d" if on else PANEL,
                 edgecolor=BLUE if on else "#334155", linewidth=1.6))
    ax.text(x, 1.0, b, ha="center", va="center", fontsize=22,
            color=BLUE if on else MUT, fontweight="bold", family="monospace")
    ax.text(x, 0.28, f"2^{n-1-i}", ha="center", va="center", fontsize=10,
            color=MUT, family="monospace")
    ax.text(x, -0.15, f"{b}x{v}={int(b)*v}", ha="center", va="center",
            fontsize=9.5, color=GREEN if on else MUT, family="monospace")
ax.text(n / 2, -0.85, "110101$_2$  =  64 + 32 + 4 + 1  =  101$_{10}$",
        ha="center", va="center", fontsize=13, color=TXT, family="monospace")
ax.text(n / 2, 1.85, "BINARY PLACE-VALUE EXPANSION", ha="center",
        fontsize=11, color=BLUE, fontweight="bold", family="monospace")
fig.tight_layout(pad=0.4)
fig.savefig(ASSETS / "math_01_place_value.png", facecolor=BG, bbox_inches="tight")
plt.close(fig)

# ---------- Diagram 2: modular clock (mod 7) ----------
m = 7
fig, ax = plt.subplots(figsize=(4.6, 4.6), dpi=200)
fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
ax.set_xlim(-1.45, 1.45); ax.set_ylim(-1.45, 1.45); ax.axis("off"); ax.set_aspect("equal")
ax.add_patch(plt.Circle((0, 0), 1.12, fill=False, edgecolor=BLUE2, linewidth=2))
ax.add_patch(plt.Circle((0, 0), 0.78, fill=False, edgecolor="#1e293b", linewidth=1))
for k in range(m):
    ang = np.pi / 2 - 2 * np.pi * k / m
    x, y = 0.95 * np.cos(ang), 0.95 * np.sin(ang)
    hi = k == 2
    ax.add_patch(plt.Circle((x, y), 0.155,
                 facecolor="#12233d" if hi else PANEL,
                 edgecolor=GREEN if hi else "#334155", linewidth=1.8 if hi else 1.1))
    ax.text(x, y, str(k), ha="center", va="center", fontsize=12,
            color=GREEN if hi else TXT, fontweight="bold", family="monospace")
# arrow 0 -> ... -> 100 steps: show 98 = 14x7 then +2
ax.annotate("", xy=(0.95 * np.cos(np.pi / 2 - 2 * np.pi * 2 / m) * 0.62,
                    0.95 * np.sin(np.pi / 2 - 2 * np.pi * 2 / m) * 0.62),
            xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", color=GREEN, linewidth=2))
ax.text(0, -0.08, "100 = 14x7 + 2", ha="center", va="center",
        fontsize=10.5, color=GREEN, family="monospace")
ax.text(0, -0.32, "100 mod 7 = 2", ha="center", va="center",
        fontsize=11.5, color=BLUE, fontweight="bold", family="monospace")
ax.text(0, 1.32, "CLOCK ARITHMETIC  (mod 7)", ha="center",
        fontsize=11, color=BLUE, fontweight="bold", family="monospace")
fig.tight_layout(pad=0.3)
fig.savefig(ASSETS / "math_01_mod_clock.png", facecolor=BG, bbox_inches="tight")
plt.close(fig)

# ---------- Diagram 3: base ladder comparison (same value across bases) ----------
fig, ax = plt.subplots(figsize=(7.0, 2.6), dpi=200)
fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
ax.set_xlim(0, 10); ax.set_ylim(0, 3.4); ax.axis("off")
rows = [("base 2", "1011010", 2), ("base 8", "132", 8), ("base 10", "90", 10),
        ("base 16", "5A", 16)]
def to_base(v, b):
    d = "0123456789ABCDEF"; s = ""
    while v: s = d[v % b] + s; v //= b
    return s or "0"
for i, (name, shown, b) in enumerate(rows):
    y = 2.9 - i * 0.72
    assert to_base(90, b) == shown, (name, to_base(90, b), shown)
    ax.text(0.3, y, name, fontsize=11, color=MUT, family="monospace", va="center")
    ax.add_patch(plt.Rectangle((2.2, y - 0.24), 2.6, 0.48, facecolor=PANEL,
                 edgecolor=BLUE2, linewidth=1.2))
    ax.text(3.5, y, shown, ha="center", va="center", fontsize=13,
            color=BLUE, fontweight="bold", family="monospace")
    ax.annotate("", xy=(6.4, y), xytext=(5.0, y),
                arrowprops=dict(arrowstyle="-|>", color="#334155", linewidth=1.3))
    ax.text(6.7, y, "= 90$_{10}$", fontsize=11, color=GREEN, family="monospace", va="center")
ax.text(5, 0.28, "ONE NUMBER, FOUR WARDROBES:  every base is just a different label for the same value",
        ha="center", fontsize=9, color=MUT, family="monospace")
fig.tight_layout(pad=0.3)
fig.savefig(ASSETS / "math_01_base_ladder.png", facecolor=BG, bbox_inches="tight")
plt.close(fig)

print("diagrams written:", [p.name for p in ASSETS.glob("math_01_*.png")])