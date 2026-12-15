"""figure_tradeoff.py -- Abbildung der Notiz (theory/identity/the-self-image.md):
Weltbild unter Eingriff gegen Eigenanteil fuer zwei Referenzen, n = 12, m = 4, eps = 0.01.

Gleichverteilte Referenz: (e_u, W_u); Randverteilungen von pi: (e_ap, W_ap), beides aus
../zusammenfassung.csv. Klassen ohne definierten Eigenanteil fehlen. Die Linien sind die
Pareto-Fronten: groesstes Weltbild unter allen Klassen mit mindestens diesem Eigenanteil.
Die gestrichelte Senkrechte ist die Schranke e_u <= 1 - 1/(2m) fuer offene Klassen.

Aufruf: python3 figure_tradeoff.py  ->  schreibt ../tradeoff_by_reference.png
Beschriftung englisch, weil die Notiz englisch ist.
"""
import os

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.lines import Line2D

CODE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(CODE)
N, M, EPS = 12, 4, 0.01

GREY = '#7A7A7A'
BLUE = '#1F5FBF'
STYLE = {
    'font.size': 9, 'axes.titlesize': 9, 'axes.labelsize': 9, 'legend.fontsize': 8,
    'xtick.labelsize': 7, 'ytick.labelsize': 7, 'axes.spines.top': False,
    'axes.spines.right': False, 'xtick.direction': 'out', 'ytick.direction': 'out',
    'axes.titlelocation': 'left', 'legend.frameon': False, 'savefig.dpi': 400,
    'savefig.bbox': 'tight', 'pdf.fonttype': 42, 'ps.fonttype': 42,
}


def punkte(d, e_col, w_col):
    p = d[['rule', e_col, w_col]].dropna().rename(columns={e_col: 'e', w_col: 'w'})
    p['w'] = p['w'].clip(lower=0.0)
    return p


def front(p):
    """Pareto-Front: nach e absteigend, nur Punkte mit mehr Weltbild als alle davor."""
    best, out = -1.0, []
    for e, w in sorted(zip(p.e, p.w), key=lambda t: (-t[0], -t[1])):
        if w > best + 1e-9:
            out.append((e, w))
            best = w
    xs, ys = [out[0][0]], [out[0][1]]
    for (e_prev, w_prev), (e, w) in zip(out, out[1:]):
        xs += [e, e]
        ys += [w_prev, w]
    return xs, ys


def draw():
    plt.rcParams.update(STYLE)
    d = pd.read_csv(os.path.join(OUT, 'zusammenfassung.csv'))
    d = d[(d.n == N) & (d.m == M) & ((d.eps - EPS).abs() < 1e-12)]
    uni = punkte(d, 'e_u', 'W_u')
    mar = punkte(d, 'e_ap', 'W_ap')
    bound = 1 - 1 / (2 * M)
    oben = mar[(mar.e > bound) & (mar.e < 1 - 1e-9) & (mar.w > 0.01)]

    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    ax.scatter(uni.e, uni.w, s=16, marker='o', facecolors='none', edgecolors=GREY,
               linewidths=0.8, zorder=2, label='uniform reference')
    ax.scatter(mar.e, mar.w, s=18, marker='^', color=BLUE, linewidths=0, zorder=3,
               label='marginals of π')
    xs, ys = front(uni)
    ax.plot(xs, ys, color=GREY, lw=1.1, ls='--', zorder=1)
    xs, ys = front(mar)
    ax.plot(xs, ys, color=BLUE, lw=1.3, zorder=1)

    ax.axvline(bound, color='0.35', lw=0.9, ls=':', zorder=0)
    ax.text(bound + 0.006, 3.42, f'bound 1 − 1/(2m) = {bound:.3f}\nfor the uniform reference',
            va='top', ha='left', fontsize=8, color='0.25')
    top = oben.loc[oben.w.idxmax()]
    ax.annotate(f'{len(oben)} classes with {oben.w.min():.3f}–{oben.w.max():.3f} bit',
                xy=(top.e, top.w), xytext=(0.905, 1.05), fontsize=8, color=BLUE,
                ha='left', va='bottom',
                arrowprops=dict(arrowstyle='-', color=BLUE, lw=0.7, shrinkA=1, shrinkB=3))

    ax.set_xlim(0.48, 1.02)
    ax.set_ylim(-0.08, 3.5)
    ax.set_xticks([0.5, 0.6, 0.7, 0.8, 0.9, 1.0])
    ax.set_yticks([0, 1, 2, 3])
    ax.set_xlabel('Self-share e, under the same reference as the world image')
    ax.set_ylabel('World image under intervention (bit)')
    ax.set_title('The gap above e = 0.875 exists only under the uniform reference')
    # Legende mit Punkt und Linienart, damit sie beide Zeichen jeder Referenz erklaert
    griff = [Line2D([0], [0], color=GREY, ls='--', lw=1.1, marker='o', ms=4.5,
                    mfc='none', mec=GREY, mew=0.8),
             Line2D([0], [0], color=BLUE, lw=1.3, marker='^', ms=5, mfc=BLUE, mew=0)]
    ax.legend(griff, ['uniform reference', 'marginals of π'], loc='upper left',
              bbox_to_anchor=(0.755, 0.80), handletextpad=0.5, handlelength=2.6,
              borderaxespad=0.0)
    return fig


if __name__ == '__main__':
    fig = draw()
    fig.savefig(os.path.join(OUT, 'tradeoff_by_reference.png'))
    plt.close(fig)
