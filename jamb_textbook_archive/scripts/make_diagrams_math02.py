"""Offline diagrams for Math 02 (Fractions, Decimals, Approximations & Percentages)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
ASSETS.mkdir(exist_ok=True)
NAVY, ORANGE, TEAL, RED = "#14213d", "#fca311", "#2a9d8f", "#d62828"

# ---------- 1. Fraction bars: 2/3 + 3/4 = 1 5/12 ----------
fig, axes = plt.subplots(3, 1, figsize=(6.8, 3.4), dpi=200)
def bar(ax, denom, filled, color, label):
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    for i in range(denom):
        fc = color if i < filled else "#ffffff"
        ax.add_patch(mpatches.Rectangle((i/denom, 0.25), 1/denom, 0.5,
                     fc=fc, ec=NAVY, lw=1.2))
    ax.text(-0.03, 0.5, label, ha="right", va="center", fontsize=11, fontweight="bold", color=NAVY)
bar(axes[0], 3, 2, "#90caf9", "2/3")
bar(axes[1], 4, 3, "#a5d6a7", "3/4")
# combined on twelfths: 8/12 + 9/12 = 17/12 (show 12-twelfth bar with 12 filled + overflow note)
ax = axes[2]
ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
for i in range(12):
    fc = "#ffcc80" if i < 12 else "#ffffff"
    ax.add_patch(mpatches.Rectangle((i/12, 0.25), 1/12, 0.5, fc=fc, ec=NAVY, lw=0.9))
# mark split 8 | 9
ax.plot([8/12, 8/12], [0.25, 0.75], color=RED, lw=2)
ax.text(4/12, 0.5, "8 twelfths", ha="center", va="center", fontsize=8.5)
ax.text(10/12, 0.5, "9 twelfths", ha="center", va="center", fontsize=8.5)
ax.text(-0.03, 0.5, "17/12", ha="right", va="center", fontsize=11, fontweight="bold", color=NAVY)
ax.text(0.5, 0.06, "LCM of 3 and 4 is 12:  8/12 + 9/12 = 17/12 = 1 whole + 5/12",
        ha="center", fontsize=9.5, color="#333")
fig.tight_layout()
fig.savefig(ASSETS / "math_02_fraction_bars.png", bbox_inches="tight")
plt.close(fig)

# ---------- 2. Bounds number line ----------
fig, ax = plt.subplots(figsize=(7.0, 2.2), dpi=200)
ax.set_xlim(4.15, 4.255); ax.set_ylim(0, 1); ax.axis("off")
ax.plot([4.15, 4.255], [0.45, 0.45], color=NAVY, lw=2)
# open/closed endpoints: closed lower, open upper
ax.plot([4.195], [0.45], marker="o", ms=9, color=TEAL, zorder=5)
ax.plot([4.205], [0.45], marker="o", ms=9, mfc="white", mec=RED, mew=2, zorder=5)
ax.annotate("", xy=(4.195, 0.45), xytext=(4.205, 0.45),
            arrowprops=dict(arrowstyle="<->", color=ORANGE, lw=2))
ax.text(4.20, 0.72, "4.20  (3 s.f.)", ha="center", fontsize=12, fontweight="bold", color=NAVY)
ax.text(4.195, 0.22, "LB = 4.195\n(included)", ha="center", fontsize=9.5, color=TEAL)
ax.text(4.205, 0.22, "UB = 4.205\n(excluded)", ha="center", fontsize=9.5, color=RED)
ax.text(4.2, 0.02, "error interval:  4.195  <=  N  <  4.205   (half of 0.01 on each side)",
        ha="center", fontsize=9.5, color="#333")
fig.tight_layout()
fig.savefig(ASSETS / "math_02_bounds_numberline.png", bbox_inches="tight")
plt.close(fig)

# ---------- 3. Successive percentage change ----------
fig, ax = plt.subplots(figsize=(6.6, 3.4), dpi=200)
labels = ["Start\nN2,000", "after -20%\nN1,600", "after -10%\nN1,440"]
vals = [2000, 1600, 1440]
bars = ax.bar(labels, vals, color=["#90caf9", "#ffcc80", "#a5d6a7"], edgecolor=NAVY, width=0.55)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width()/2, v + 40, f"N{v:,}", ha="center", fontsize=11, fontweight="bold", color=NAVY)
ax.annotate("", xy=(1.28, 1600), xytext=(-0.28, 2000),
            arrowprops=dict(arrowstyle="->", color=RED, lw=1.8, connectionstyle="arc3,rad=-0.25"))
ax.text(0.5, 1930, "-20%", ha="center", fontsize=11, color=RED, fontweight="bold")
ax.annotate("", xy=(2.28, 1440), xytext=(0.72, 1600),
            arrowprops=dict(arrowstyle="->", color=RED, lw=1.8, connectionstyle="arc3,rad=-0.25"))
ax.text(1.5, 1560, "-10%", ha="center", fontsize=11, color=RED, fontweight="bold")
ax.set_ylim(0, 2300)
ax.set_ylabel("Price (Naira)", fontsize=10)
ax.set_title("Successive discounts are NOT additive:  -20% then -10% = -28% in total",
             fontsize=10.5, color=NAVY)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(ASSETS / "math_02_percent_change.png", bbox_inches="tight")
plt.close(fig)

print("diagrams saved:", sorted(p.name for p in ASSETS.glob("math_02_*.png")))