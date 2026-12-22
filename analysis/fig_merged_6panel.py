"""Merged 6-panel figure: Fig. 1 (units) + Fig. 3 (temperature)."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fig_coar_style as S
import units_figure as U
import temperature_figure as T
plt = S.plt

def main():
    z = np.load(os.path.join(S.OUT, "01_lee_benchmark.npz"))
    recs = list(np.load(os.path.join(S.OUT, "02_store_types.npy"), allow_pickle=True))
    fig = plt.figure(figsize=(S.W2, 158 * S.MM))
    gs = fig.add_gridspec(2, 3, width_ratios=(1.10, 1.10, 1.28), height_ratios=(1, 1),
                          wspace=0.74, hspace=0.82, left=0.06, right=0.988, top=0.97, bottom=0.11)
    # row 1: units (Fig. 1)
    ax = fig.add_subplot(gs[0, 0]); U.panel_a(ax, z["psi"]); S.label(ax, "a", x=-0.27)
    ax = fig.add_subplot(gs[0, 1]); U.panel_b(ax, z);        S.label(ax, "b", x=-0.25)
    ax = fig.add_subplot(gs[0, 2]); U.panel_c(ax, recs);     S.label(ax, "c", x=-0.83)
    # row 2: temperature (Fig. 3)
    ax = fig.add_subplot(gs[1, 0]); T.panel_a(ax);           S.label(ax, "d", x=-0.27)
    ax = fig.add_subplot(gs[1, 1]); T.panel_b(ax);           S.label(ax, "e", x=-0.20, y=0.90)
    ax = fig.add_subplot(gs[1, 2]); T.panel_c(ax);           S.label(ax, "f", x=-0.22)
    S.save(fig, "fig_merged_6panel")
    print("saved fig_merged_6panel.pdf / .png")

if __name__ == "__main__":
    main()
