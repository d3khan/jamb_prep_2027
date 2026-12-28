"""Dark-themed diagrams for MATH 02: Fractions, Decimals, Approximations & Percentages."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

ASSETS = Path(__file__).resolve().parent.parent / "assets"
BG = "#0b0f17"; PANEL = "#0e1626"; BLUE = "#38bdf8"; BLUE2 = "#3b82f6"
TXT = "#dbe4f0"; MUT = "#64748b"; GREEN = "#4ade80"; AMBER = "#fbbf24"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": TXT})

# ---------- Diagram 1: 2/3 + 3/4 = 17/12 on a twelfths grid ----------
# verify: 2/3 + 3/4 = 8/12 + 9/12 = 17/12
assert 2 * 4 + 3 * 3 == 17 and 3 * 4 == 12
fig, ax = plt.subplots(figsize=(7.4, 3.1), dpi=200)
fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
ax.set_xlim(-0.35, 2.6); ax.set_ylim(-1.15, 1.75); ax.axis("off")

def bar(y, parts, filled, color, label):
    """Draw a bar of unit length split into `parts`, first `filled` shaded."""
    ax.text(-0.3, y + 0.16, label, fontsize=10, color=MUT, family="monospace", va="center")
    for k in range(parts):
        on = k < filled
        ax.add_patch(plt.Rectangle((k / parts, y), 1 / parts, 0.34,
                     facecolor=color if on else PANEL,
                     edgecolor=color if on else "#334155", linewidth=1.2))
    ax.text(1.06, y + 0.16, f"= {filled}/{parts}", fontsize=10.5,
            color=color, family="monospace", va="center", fontweight="bold")

bar(1.05, 3, 2, BLUE, "2/3")
bar(0.55, 4, 3, AMBER, "3/4")
# twelfths result: 17 twelfths = one whole + 5/12
y = -0.1
ax.text(-0.3, y + 0.16, "12ths", fontsize=10, color=MUT, family="monospace", va="center")
for k in range(12):
    on = k < 12  # first whole bar
    ax.add_patch(plt.Rectangle((k / 12, y), 1 / 12, 0.34,
                 facecolor=GREEN if k < 12 else PANEL,
                 edgecolor=GREEN if k < 12 else "#334155", linewidth=1.0))
for k in range(12, 17):
    ax.add_patch(plt.Rectangle(((k - 12) / 12 + 1.12, y), 1 / 12, 0.34,
                 facecolor=GREEN, edgecolor=GREEN, linewidth=1.0, alpha=0.55))
ax.plot([1.06, 1.06], [y - 0.06, y + 0.4], color=MUT, linewidth=1)
ax.text(1.62, y + 0.62, "8/12 + 9/12 = 17/12 = 1 5/12", fontsize=12,
        color=GREEN, family="monospace", fontweight="bold")
ax.text(-0.3, y - 0.42, "LCM of 3 and 4 is 12  ->  both fractions rewritten in twelfths",
        fontsize=9, color=MUT, family="monospace")
ax.text(1.15, 1.55, "ADDING FRACTIONS ON A COMMON DENOMINATOR", fontsize=11,
        color=BLUE, fontweight="bold", family="monospace")
fig.tight_layout(pad=0.3)
fig.savefig(ASSETS / "math_02_fraction_bars.png", facecolor=BG, bbox_inches="tight")
plt.close(fig)

# ---------- Diagram 2: bounds interval for a measurement to 1 d.p. ----------
# L = 8.5 cm to 1 d.p.  =>  8.45 <= L < 8.55
lo, hi, val = 8.45, 8.55, 8.5
fig, ax = plt.subplots(figsize=(7.2, 2.3), dpi=200)
fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
ax.set_xlim(8.38, 8.62); ax.set_ylim(-0.85, 1.15); ax.axis("off")
ax.add_patch(plt.Rectangle((lo, 0.1), hi - lo, 0.34, facecolor="#12233d",
             edgecolor=BLUE2, linewidth=1.6))
for x, lab in [(lo, "8.45\n(lower bound)"), (val, "8.50\n(measured)"), (hi, "8.55\n(upper bound)")]:
    col = GREEN if x == val else BLUE
    ax.plot([x, x], [0.05, 0.5], color=col, linewidth=1.6)
    ax.text(x, -0.28, lab, ha="center", va="top", fontsize=9.5,
            color=col, family="monospace")
ax.annotate("", xy=(hi - 0.002, 0.27), xytext=(lo + 0.002, 0.27),
            arrowprops=dict(arrowstyle="<->", color=MUT, linewidth=1.2))
ax.text(val, 0.72, "any value in  8.45 <= L < 8.55  rounds to 8.5 (1 d.p.)",
        ha="center", fontsize=10.5, color=TXT, family="monospace")
ax.text(8.5, 1.02, "UPPER & LOWER BOUNDS OF A ROUNDED MEASUREMENT", ha="center",
        fontsize=11, color=BLUE, fontweight="bold", family="monospace")
ax.text(8.5, -0.72, "max product uses 8.55 x 4.55 ; min product uses 8.45 x 4.45",
        ha="center", fontsize=9, color=MUT, family="monospace")
fig.tight_layout(pad=0.3)
fig.savefig(ASSETS / "math_02_bounds_numberline.png", facecolor=BG, bbox_inches="tight")
plt.close(fig)

# ---------- Diagram 3: successive percentage change ----------
# 100 -> +20% -> 120 -> -10% -> 108 : net +8%
assert abs(100 * 1.2 * 0.9 - 108) < 1e-9
vals = [100, 120, 108]
labels = ["start\n100", "after +20%\n120", "after -10%\n108"]
colors = [MUT, BLUE, GREEN]
fig, ax = plt.subplots(figsize=(6.8, 3.0), dpi=200)
fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
xs = [0, 1, 2]
ax.bar(xs, vals, width=0.55, color=colors, edgecolor="#334155", linewidth=1.2)
for x, v in zip(xs, vals):
    ax.text(x, v + 2.5, str(v), ha="center", fontsize=13, color=TXT,
            family="monospace", fontweight="bold")
ax.annotate("", xy=(0.85, 120), xytext=(0.15, 100),
            arrowprops=dict(arrowstyle="-|>", color=BLUE, linewidth=2))
ax.text(0.5, 116, "+20%", ha="center", fontsize=12, color=BLUE, family="monospace", fontweight="bold")
ax.annotate("", xy=(1.85, 108), xytext=(1.15, 120),
            arrowprops=dict(arrowstyle="-|>", color=AMBER, linewidth=2))
ax.text(1.5, 117, "-10%", ha="center", fontsize=12, color=AMBER, family="monospace")
ax.set_xticks(xs); ax.set_xticklabels(labels, fontsize=10, family="monospace", color=TXT)
ax.set_ylim(0, 140); ax.set_yticks([])
for s in ax.spines.values():
    s.set_visible(False)
ax.tick_params(length=0)
ax.text(1, 132, "SUCCESSIVE PERCENTAGE CHANGES MULTIPLY, THEY DO NOT ADD",
        ha="center", fontsize=10.5, color=BLUE, fontweight="bold", family="monospace")
ax.text(1, -18, "1.20 x 0.90 = 1.08  ->  net change = +8%,  NOT +20% - 10% = +10%",
        ha="center", fontsize=9.5, color=MUT, family="monospace")
fig.tight_layout(pad=0.3)
fig.savefig(ASSETS / "math_02_percent_change.png", facecolor=BG, bbox_inches="tight")
plt.close(fig)

print("diagrams written:", [p.name for p in ASSETS.glob("math_02_*.png")])