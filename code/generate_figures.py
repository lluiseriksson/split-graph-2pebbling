#!/usr/bin/env python3
"""Generate publication-grade vector PDF figures for the split-graph pebbling paper."""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Computer Modern Roman", "DejaVu Serif", "Times New Roman"],
    "mathtext.fontset": "cm",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8.3,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

OUT_DIR = Path(__file__).resolve().parent.parent / "paper" / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def draw_arrow(ax, p1, p2, color="#1f4e79", lw=1.4, style="-|>", ls="-", rad=0.0, alpha=1.0, zorder=2):
    arr = FancyArrowPatch(
        p1, p2,
        arrowstyle=style,
        mutation_scale=11,
        linewidth=lw,
        linestyle=ls,
        color=color,
        connectionstyle=f"arc3,rad={rad}",
        alpha=alpha,
        zorder=zorder,
    )
    ax.add_patch(arr)


def draw_node(ax, xy, label, fc="#eef4fa", ec="#1f4e79", r=0.24, fontsize=9, zorder=4):
    c = Circle(xy, r, facecolor=fc, edgecolor=ec, linewidth=1.4, zorder=zorder)
    ax.add_patch(c)
    ax.text(xy[0], xy[1], label, ha="center", va="center", fontsize=fontsize, zorder=zorder + 1)


def make_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.45), gridspec_kw={"width_ratios": [1.0, 1.38]})

    # Panel (a): Case r in C (depth <= 2 DAG)
    ax1.set_xlim(-0.25, 5.2)
    ax1.set_ylim(-0.55, 4.35)
    ax1.axis("off")
    ax1.set_title(r"(a) Target $r \in C$: depth-$\leq 2$ DAG compression", pad=8, fontweight="bold")

    box_a2 = FancyBboxPatch((0.05, 1.70), 1.35, 2.25, boxstyle="round,pad=0.08,rounding_size=0.14",
                            fc="#f7f9fc", ec="#5b7c99", lw=1.1)
    box_i1 = FancyBboxPatch((0.05, 0.20), 1.35, 1.15, boxstyle="round,pad=0.08,rounding_size=0.14",
                            fc="#f7f9fc", ec="#5b7c99", lw=1.1)
    box_a1 = FancyBboxPatch((2.15, 0.95), 1.35, 3.00, boxstyle="round,pad=0.08,rounding_size=0.14",
                            fc="#eef6ee", ec="#2e6f40", lw=1.2)
    for b in (box_a2, box_i1, box_a1):
        ax1.add_patch(b)

    ax1.text(0.72, 3.76, r"$A_2 = I \setminus N(r)$", ha="center", va="center", fontsize=8.8, color="#1f3b54")
    ax1.text(0.72, 1.18, r"$I_1 = I \cap N(r)$", ha="center", va="center", fontsize=8.8, color="#1f3b54")
    ax1.text(2.82, 3.76, r"$A_1 = C \setminus \{r\}$", ha="center", va="center", fontsize=8.8, color="#1b4d2b")

    w1, w2 = (0.72, 3.05), (0.72, 2.20)
    y1 = (0.72, 0.60)
    c1, c2, c3 = (2.82, 3.10), (2.82, 2.25), (2.82, 1.40)
    r_node = (4.55, 1.95)

    for p, lbl in [(w1, r"$w_1$"), (w2, r"$w_2$"), (y1, r"$y$")]:
        draw_node(ax1, p, lbl, fc="#ffffff", ec="#2c5f8a", r=0.22)
    for p, lbl in [(c1, r"$c_1$"), (c2, r"$c_2$"), (c3, r"$c_3$")]:
        draw_node(ax1, p, lbl, fc="#e2f2e4", ec="#2e6f40", r=0.22)
    draw_node(ax1, r_node, r"$r$", fc="#fde8e8", ec="#a61c1c", r=0.26, fontsize=10)

    draw_arrow(ax1, (0.95, 3.05), (2.59, 3.10), color="#1f4e79", lw=1.5)
    draw_arrow(ax1, (0.94, 2.95), (2.61, 2.32), color="#1f4e79", lw=1.5)
    draw_arrow(ax1, (0.95, 2.20), (2.59, 2.24), color="#1f4e79", lw=1.5)
    draw_arrow(ax1, (0.94, 2.11), (2.61, 1.47), color="#1f4e79", lw=1.5)
    draw_arrow(ax1, (0.95, 0.62), (4.29, 1.83), color="#1f4e79", lw=1.5, rad=0.14)
    draw_arrow(ax1, (0.94, 0.68), (2.61, 1.35), color="#5b7c99", lw=1.1, ls=":")
    for cp in (c1, c2, c3):
        draw_arrow(ax1, (cp[0] + 0.23, cp[1]), (r_node[0] - 0.26, r_node[1] + (cp[1] - r_node[1]) * 0.14),
                   color="#2e6f40", lw=1.6)

    draw_arrow(ax1, (2.65, 2.90), (2.65, 2.45), color="#b22222", lw=1.2, ls="--", style="<->", rad=0.38)
    ax1.text(2.22, 2.68, r"$\times$", color="#b22222", fontsize=11, fontweight="bold", ha="center", va="center")
    draw_arrow(ax1, (2.62, 3.26), (0.92, 3.24), color="#b22222", lw=1.1, ls="--", rad=0.28)
    ax1.text(1.77, 3.57, r"$\times$ no $C \to I\setminus\{r\}$", color="#b22222", fontsize=7.8, ha="center")

    ax1.text(2.50, -0.25, r"Max directed path length $L \leq 2$ ($D(v) \leq 1$ on $A_1 \cup I_1$)",
             ha="center", va="center", fontsize=8.2, color="#333333",
             bbox=dict(boxstyle="round,pad=0.25", fc="#fffdf5", ec="#d0c8b0", lw=0.8))

    # Panel (b): Case r in I (depth <= 3 DAG)
    ax2.set_xlim(-0.2, 6.85)
    ax2.set_ylim(-0.55, 4.35)
    ax2.axis("off")
    ax2.set_title(r"(b) Target $r \in I$: depth-$\leq 3$ DAG and parity-absorption routing", pad=8, fontweight="bold")

    b_i3 = FancyBboxPatch((0.0, 2.15), 1.3, 1.80, boxstyle="round,pad=0.08,rounding_size=0.14",
                          fc="#f7f9fc", ec="#5b7c99", lw=1.1)
    b_i2 = FancyBboxPatch((0.0, 0.35), 1.3, 1.45, boxstyle="round,pad=0.08,rounding_size=0.14",
                          fc="#f7f9fc", ec="#5b7c99", lw=1.1)
    b_c0 = FancyBboxPatch((1.95, 1.15), 1.55, 2.80, boxstyle="round,pad=0.08,rounding_size=0.14",
                          fc="#eef6ee", ec="#2e6f40", lw=1.2)
    b_c1 = FancyBboxPatch((4.15, 0.45), 1.3, 2.60, boxstyle="round,pad=0.08,rounding_size=0.14",
                          fc="#fdf5e6", ec="#b36b00", lw=1.2)
    for b in (b_i3, b_i2, b_c0, b_c1):
        ax2.add_patch(b)

    ax2.text(0.65, 3.76, r"$I_3$ ($\operatorname{dist}=3$)", ha="center", va="center", fontsize=8.5, color="#1f3b54")
    ax2.text(0.65, 1.62, r"$I_2$ ($\operatorname{dist}=2$)", ha="center", va="center", fontsize=8.5, color="#1f3b54")
    ax2.text(2.72, 3.76, r"$C_0 = C \setminus N(r)$", ha="center", va="center", fontsize=8.5, color="#1b4d2b")
    ax2.text(4.80, 2.88, r"$C_1 = N(r)$", ha="center", va="center", fontsize=8.5, color="#8a5200")

    u1, u2 = (0.65, 3.12), (0.65, 2.48)
    w_node = (0.65, 0.98)
    f_node, cstar = (2.78, 3.05), (2.78, 1.85)
    c1a, c1b = (4.80, 2.25), (4.80, 1.05)
    r2 = (6.32, 1.65)

    draw_node(ax2, u1, r"$u_1$", fc="#ffffff", ec="#2c5f8a", r=0.22)
    draw_node(ax2, u2, r"$u_2$", fc="#ffffff", ec="#2c5f8a", r=0.22)
    draw_node(ax2, w_node, r"$w$", fc="#ffffff", ec="#2c5f8a", r=0.22)
    draw_node(ax2, f_node, r"$f$", fc="#d9f0dc", ec="#1b5e20", r=0.23)
    ax2.text(2.78, 2.66, r"$f \in F$ (odd $y$)", fontsize=7.6, ha="center", va="center", color="#1b5e20")
    draw_node(ax2, cstar, r"$c^*$", fc="#e8f5e9", ec="#2e6f40", r=0.23)
    ax2.text(2.78, 1.43, r"$c^* \notin F$ (even $y$)", fontsize=7.6, ha="center", va="center", color="#2e6f40")

    draw_node(ax2, c1a, r"$c_1$", fc="#fff2cc", ec="#b36b00", r=0.22)
    draw_node(ax2, c1b, r"$c_1'$", fc="#fff2cc", ec="#b36b00", r=0.22)
    draw_node(ax2, r2, r"$r$", fc="#fde8e8", ec="#a61c1c", r=0.26, fontsize=10)

    draw_arrow(ax2, (0.88, 3.12), (2.54, 3.06), color="#1f4e79", lw=1.5)
    draw_arrow(ax2, (0.87, 3.00), (2.56, 1.94), color="#1f4e79", lw=1.5)
    draw_arrow(ax2, (0.88, 2.45), (2.55, 1.88), color="#1f4e79", lw=1.5)
    draw_arrow(ax2, (0.88, 1.00), (4.56, 1.05), color="#1f4e79", lw=1.5)
    draw_arrow(ax2, (0.86, 1.09), (2.55, 1.79), color="#5b7c99", lw=1.1, ls=":")

    draw_arrow(ax2, (3.01, 2.98), (4.58, 2.32), color="#2e6f40", lw=1.5)
    draw_arrow(ax2, (3.01, 1.88), (4.58, 2.18), color="#2e6f40", lw=1.5)
    draw_arrow(ax2, (3.00, 1.78), (4.58, 1.12), color="#2e6f40", lw=1.5)

    draw_arrow(ax2, (5.03, 2.18), (6.07, 1.73), color="#b36b00", lw=1.6)
    draw_arrow(ax2, (5.03, 1.12), (6.07, 1.57), color="#b36b00", lw=1.6)

    draw_arrow(ax2, (2.42, 2.92), (2.42, 2.02), color="#b22222", lw=1.15, ls="--", style="<->", rad=0.35)
    ax2.text(2.12, 2.46, r"$\times$", color="#b22222", fontsize=11, fontweight="bold", ha="center", va="center")
    draw_arrow(ax2, (4.62, 2.02), (4.62, 1.28), color="#b22222", lw=1.15, ls="--", style="<->", rad=0.35)
    ax2.text(4.28, 1.65, r"$\times$", color="#b22222", fontsize=11, fontweight="bold", ha="center", va="center")
    draw_arrow(ax2, (4.76, 2.49), (2.96, 3.22), color="#b22222", lw=1.15, ls="--", rad=0.35)
    ax2.text(3.98, 3.44, r"$\times$ no $C_1 \to C_0$", color="#b22222", fontsize=7.8, ha="center")

    ax2.text(3.40, -0.25, r"Optimal routing maximizes $k_0$: forbidden $C_0 \to C_0$, $C_1 \to C$, and $C \to I\setminus\{r\}$ ($L \leq 3$)",
             ha="center", va="center", fontsize=8.2, color="#333333",
             bbox=dict(boxstyle="round,pad=0.25", fc="#fffdf5", ec="#d0c8b0", lw=0.8))

    fig.tight_layout(pad=0.6)
    fig.savefig(OUT_DIR / "fig1_dag_compression.pdf", bbox_inches="tight")
    plt.close(fig)


def make_fig2():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.35), gridspec_kw={"width_ratios": [1.02, 1.18]})

    ax1.set_xlim(-0.2, 5.6)
    ax1.set_ylim(-0.2, 4.4)
    ax1.axis("off")
    ax1.set_title(r"(a) Sharp $\mathrm{diam}=3$ extremal families ($\delta=1$ vs. Class 0)", pad=8, fontweight="bold")

    ax1.text(2.7, 4.18, r"Non-Class-0 ($\delta=1$): $K_m + \{r,u\}$ ($\pi_t = n + 8t - 4$)",
             ha="center", va="center", fontsize=8.8, fontweight="bold", color="#1f4e79")
    top_bg = FancyBboxPatch((1.35, 2.50), 2.7, 1.35, boxstyle="round,pad=0.06,rounding_size=0.14",
                            fc="#eef4fa", ec="#1f4e79", lw=1.1)
    ax1.add_patch(top_bg)
    ax1.text(2.7, 3.70, r"Clique $K_m$ ($m \geq 2$)", ha="center", va="center", fontsize=8.0, color="#1f4e79")

    u_top = (0.45, 3.05)
    c0_top = (1.80, 3.05)
    c2_top = (2.70, 3.30)
    c3_top = (2.70, 2.78)
    c1_top = (3.60, 3.05)
    r_top = (4.95, 3.05)

    clique_pts = [c0_top, c2_top, c3_top, c1_top]
    for i in range(len(clique_pts)):
        for j in range(i + 1, len(clique_pts)):
            ax1.plot([clique_pts[i][0], clique_pts[j][0]], [clique_pts[i][1], clique_pts[j][1]],
                     color="#6c8ead", lw=1.1, zorder=1)
    ax1.plot([u_top[0], c0_top[0]], [u_top[1], c0_top[1]], color="#1f4e79", lw=1.6, zorder=1)
    ax1.plot([c1_top[0], r_top[0]], [c1_top[1], r_top[1]], color="#a61c1c", lw=1.6, zorder=1)

    draw_node(ax1, u_top, r"$u$", fc="#fff2cc", ec="#b36b00", r=0.22)
    draw_node(ax1, c0_top, r"$c_0$", fc="#ffffff", ec="#1f4e79", r=0.20)
    draw_node(ax1, c2_top, r"$1$", fc="#ffffff", ec="#1f4e79", r=0.17, fontsize=8)
    draw_node(ax1, c3_top, r"$1$", fc="#ffffff", ec="#1f4e79", r=0.17, fontsize=8)
    draw_node(ax1, c1_top, r"$c_1$", fc="#ffffff", ec="#1f4e79", r=0.20)
    draw_node(ax1, r_top, r"$r$", fc="#fde8e8", ec="#a61c1c", r=0.22)
    ax1.text(0.45, 2.58, r"$8t-1$", ha="center", va="center", fontsize=8.3, color="#8a5200", fontweight="bold")
    ax1.text(1.80, 2.66, r"$0$", ha="center", va="center", fontsize=8.0, color="#333")
    ax1.text(3.60, 2.66, r"$0$", ha="center", va="center", fontsize=8.0, color="#333")
    ax1.text(4.95, 2.58, r"$0$", ha="center", va="center", fontsize=8.3, color="#a61c1c")

    ax1.plot([0.0, 5.4], [2.20, 2.20], color="#cccccc", lw=0.9, ls="--")

    ax1.text(2.7, 1.95, r"Class 0 ($\delta=a \geq 3$): $G_{a,a}$ ($G_8=G_{3,3}$ vs. $G_{4,4}$)",
             ha="center", va="center", fontsize=8.8, fontweight="bold", color="#2e6f40")
    bot_bg = FancyBboxPatch((1.35, 0.15), 2.7, 1.50, boxstyle="round,pad=0.06,rounding_size=0.14",
                            fc="#eef6ee", ec="#2e6f40", lw=1.1)
    ax1.add_patch(bot_bg)
    ax1.text(2.7, 1.50, r"Clique $K_{2a} = C_0 \sqcup C_1$", ha="center", va="center", fontsize=8.0, color="#1b4d2b")

    u_bot = (0.45, 0.82)
    r_bot = (4.95, 0.82)
    c0_pts = [(1.90, 1.15), (1.90, 0.82), (1.90, 0.49)]
    c1_pts = [(3.50, 1.15), (3.50, 0.82), (3.50, 0.49)]
    for p in c0_pts:
        ax1.plot([u_bot[0], p[0]], [u_bot[1], p[1]], color="#b36b00", lw=1.2, zorder=1)
    for p in c1_pts:
        ax1.plot([r_bot[0], p[0]], [r_bot[1], p[1]], color="#a61c1c", lw=1.2, zorder=1)
    for p in c0_pts:
        for q in c1_pts:
            ax1.plot([p[0], q[0]], [p[1], q[1]], color="#7eb087", lw=0.75, alpha=0.8, zorder=1)
    ax1.plot([1.90, 1.90], [0.49, 1.15], color="#2e6f40", lw=1.2, zorder=1)
    ax1.plot([3.50, 3.50], [0.49, 1.15], color="#2e6f40", lw=1.2, zorder=1)

    draw_node(ax1, u_bot, r"$u$", fc="#fff2cc", ec="#b36b00", r=0.22)
    draw_node(ax1, r_bot, r"$r$", fc="#fde8e8", ec="#a61c1c", r=0.22)
    for p in c0_pts:
        draw_node(ax1, p, "", fc="#d9f0dc", ec="#2e6f40", r=0.11)
    for p in c1_pts:
        draw_node(ax1, p, "", fc="#d9f0dc", ec="#2e6f40", r=0.11)
    ax1.text(1.90, 0.27, r"$C_0$ ($a$)", ha="center", va="center", fontsize=7.8, color="#1b4d2b")
    ax1.text(3.50, 0.27, r"$C_1$ ($a$)", ha="center", va="center", fontsize=7.8, color="#1b4d2b")
    ax1.text(0.45, 0.35, r"$\deg=a$", ha="center", va="center", fontsize=7.8, color="#8a5200")
    ax1.text(4.95, 0.35, r"$\deg=a$", ha="center", va="center", fontsize=7.8, color="#a61c1c")

    # Panel (b)
    ts = np.array([1, 2, 3, 4])
    pi_k5_2l = 11 + 8 * (ts - 1)
    pi_g8 = 8 * ts
    ub_g44 = 10 + 8 * (ts - 1)
    pi_g44 = np.array([10, 16, 24, 32])

    ax2.plot(ts, pi_k5_2l, "o-", color="#1f4e79", lw=2.0, ms=6.2,
             label=r"$K_5 + \{r,u\}$ ($\delta=1$: $\pi_t = n + 8t - 4$)")
    ax2.plot(ts, ub_g44, "s--", color="#b22222", lw=1.7, ms=5.5, alpha=0.88,
             label=r"Theorem 1.2 bound for $G_{4,4}$: $\pi_1(G_{4,4}) + 8(t-1)$")
    ax2.plot(ts, pi_g44, "D-", color="#d97706", lw=2.4, ms=7.2,
             label=r"Exact $\pi_t(G_{4,4})$ ($\pi_1=10$, $\pi_t=8t$ for $t \geq 2$)")
    ax2.plot(ts, pi_g8, "^--", color="#2e6f40", lw=1.8, ms=6.0, markerfacecolor="#ffffff", markeredgewidth=1.6,
             label=r"Exact $\pi_t(G_8) = 8t = \pi_1(G_8) + 8(t-1)$")

    ax2.fill_between(ts[1:], pi_g44[1:], ub_g44[1:], color="#f59e0b", alpha=0.18)
    ax2.annotate(r"Frontier gap $\Delta_t = 2$" + "\n" + r"($\pi_2 = 16 < 18$)",
                 xy=(2.02, 17.0), xytext=(2.48, 12.8),
                 arrowprops=dict(arrowstyle="->", color="#9a3412", lw=1.2),
                 fontsize=8.2, color="#9a3412",
                 bbox=dict(boxstyle="round,pad=0.24", fc="#fffbeb", ec="#d97706", lw=0.8))

    ax2.set_xticks(ts)
    ax2.set_xlim(0.85, 4.15)
    ax2.set_ylim(6, 37)
    ax2.set_xlabel(r"Target multiplicity $t$")
    ax2.set_ylabel(r"$t$-pebbling number $\pi_t(G)$")
    ax2.set_title(r"(b) Sharpness vs. sub-maximal jump in $G_{4,4}$", pad=8, fontweight="bold")
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.95)

    fig.tight_layout(pad=0.6)
    fig.savefig(OUT_DIR / "fig2_extremal_and_frontier.pdf", bbox_inches="tight")
    plt.close(fig)


def make_fig3():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.25), gridspec_kw={"width_ratios": [1.12, 1.0]})

    # Panel (a): Exact census of all 164 connected split graphs (n <= 7)
    diams = np.array([0, 1, 2, 3])
    totals = np.array([1, 6, 92, 65])
    class0 = np.array([1, 6, 52, 0])
    thm2_eq = np.array([1, 6, 74, 65])

    w = 0.26
    b1 = ax1.bar(diams - w, totals, width=w, color="#4a7bb7", edgecolor="#1f4e79", label="Total connected splits (all 2PP)")
    b2 = ax1.bar(diams, thm2_eq, width=w, color="#e69f00", edgecolor="#9a6300", label=r"Exact Theorem 1.2 equality ($t=2,3$)")
    b3 = ax1.bar(diams + w, class0, width=w, color="#2e8b57", edgecolor="#1b4d2b", label=r"Class 0 ($\pi(G)=n$)")

    for bars in (b1, b2, b3):
        for bar in bars:
            h = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width() / 2, h + 1.5, f"{int(h)}",
                     ha="center", va="bottom", fontsize=8.2)

    ax1.annotate(r"First Class-0 $\mathrm{diam}=3$ split" + "\noccurs at $n=8$ ($G_8$)",
                 xy=(3 + w, 4.0), xytext=(3.05, 86),
                 arrowprops=dict(arrowstyle="->", color="#1b4d2b", lw=1.2, connectionstyle="arc3,rad=-0.12"),
                 fontsize=7.8, color="#1b4d2b", ha="center",
                 bbox=dict(boxstyle="round,pad=0.22", fc="#eef6ee", ec="#2e6f40", lw=0.8))

    ax1.set_xticks(diams)
    ax1.set_xticklabels([r"$d=0$", r"$d=1$", r"$d=2$", r"$d=3$"])
    ax1.set_xlim(-0.55, 3.82)
    ax1.set_ylim(0, 108)
    ax1.set_ylabel("Number of graphs")
    ax1.set_title(r"(a) Exhaustive census of all 164 split graphs ($n \leq 7$)", pad=8, fontweight="bold")
    ax1.grid(axis="y", linestyle=":", alpha=0.5)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.95)

    # Panel (b): (K3 + leaf) box K2 strict product drop (pi = 9 < 10)
    # Paw graph labeling matching Section 6(3): clique {0, 2, 3} with hub 0, leaf 1 adj to 0
    ax2.set_xlim(-0.2, 5.05)
    ax2.set_ylim(-0.15, 3.80)
    ax2.axis("off")
    ax2.set_title(r"(b) Strict drop $\pi((K_3+\mathrm{leaf})$" + "\u25a1" + r"$K_2)=9 < 2\pi(K_3+\mathrm{leaf})$", pad=8, fontweight="bold")

    # Distinct x-coordinates for all 4 vertices so vertical matching edges never overlap
    p1 = {1: (0.58, 2.40), 0: (1.65, 2.40), 2: (2.60, 2.95), 3: (3.35, 2.02)}
    p0 = {1: (0.58, 0.72), 0: (1.65, 0.72), 2: (2.60, 1.27), 3: (3.35, 0.34)}

    box1 = FancyBboxPatch((0.10, 1.70), 3.92, 1.58, boxstyle="round,pad=0.06,rounding_size=0.14",
                          fc="#f7f9fc", ec="#5b7c99", lw=1.0)
    box0 = FancyBboxPatch((0.10, 0.02), 3.92, 1.58, boxstyle="round,pad=0.06,rounding_size=0.14",
                          fc="#f7f9fc", ec="#5b7c99", lw=1.0)
    ax2.add_patch(box1)
    ax2.add_patch(box0)
    ax2.text(4.52, 2.49, r"Layer $G_1$", ha="center", va="center", fontsize=8.8, color="#1f4e79", fontweight="bold")
    ax2.text(4.52, 0.81, r"Layer $G_0$", ha="center", va="center", fontsize=8.8, color="#1f4e79", fontweight="bold")

    edges_base = [(0, 1), (0, 2), (0, 3), (2, 3)]
    for u, v in edges_base:
        ax2.plot([p1[u][0], p1[v][0]], [p1[u][1], p1[v][1]], color="#4a7bb7", lw=1.35, zorder=2)
        ax2.plot([p0[u][0], p0[v][0]], [p0[u][1], p0[v][1]], color="#4a7bb7", lw=1.35, zorder=2)
    for u in (0, 1, 2, 3):
        ax2.plot([p1[u][0], p0[u][0]], [p1[u][1], p0[u][1]], color="#888888", lw=1.05, ls="--", zorder=1)

    lbl1 = {0: "0", 1: "7", 2: "1", 3: "0"}
    lbl0 = {0: "0", 1: "0", 2: "0", 3: r"$r$"}
    for u in (0, 1, 2, 3):
        fc1 = "#fff2cc" if u in (1, 2) else "#ffffff"
        ec1 = "#b36b00" if u in (1, 2) else "#2c5f8a"
        draw_node(ax2, p1[u], lbl1[u], fc=fc1, ec=ec1, r=0.19)
        fc0 = "#fde8e8" if u == 3 else "#ffffff"
        ec0 = "#a61c1c" if u == 3 else "#2c5f8a"
        draw_node(ax2, p0[u], lbl0[u], fc=fc0, ec=ec0, r=0.19)

    # Explicit vertex labels matching Section 6(3): 1 (leaf), 0 (hub), 2, 3
    vtxt1 = {1: (0.58, 2.78, "1 (leaf)"), 0: (1.65, 2.78, "0 (hub)"), 2: (2.96, 3.04, "2"), 3: (3.70, 2.02, "3")}
    vtxt0 = {1: (0.58, 0.34, "1 (leaf)"), 0: (1.65, 0.34, "0 (hub)"), 2: (2.96, 1.36, "2"), 3: (3.70, 0.34, "3")}
    for _, (vx, vy, vlab) in vtxt1.items():
        ax2.text(vx, vy, vlab, ha="center", va="center", fontsize=7.2, color="#334155")
    for _, (vx, vy, vlab) in vtxt0.items():
        ax2.text(vx, vy, vlab, ha="center", va="center", fontsize=7.2, color="#334155")

    ax2.text(2.08, 3.52, r"8 pebbles ($D(1,1)=7, D(2,1)=1$) fail target $r=(3,0)$; every 9 pebbles succeed",
             ha="center", va="center", fontsize=7.8, color="#333333")

    fig.tight_layout(pad=0.6)
    fig.savefig(OUT_DIR / "fig3_census_n7.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    print("Regenerated fig1_dag_compression.pdf, fig2_extremal_and_frontier.pdf, fig3_census_n7.pdf")
