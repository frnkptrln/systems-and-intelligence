"""figure.py -- Abbildung 1: Weltbild gegen Eigenanteil (Pareto-Fronten), m = 4, eps = 0,01.
Eingaben: zusammenfassung.csv, pareto_punkte.csv (analysis.py). Ausgabe: pareto_fronten.png.
"""
import glob as _glob, os, pathlib
_plugins = os.environ.get("CS_PLUGINS") or (os.environ["CS_WORKDIR"].rpartition("/claude-science-work/")[0] if os.environ.get("CS_WORKDIR") else os.environ.get("HOME", "")) + "/.claude/plugins/synced/*"
try:
    _helper_files = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-figure-style/kernel.py") if os.path.isfile(f) and os.access(f, os.R_OK) and (_plugins == os.environ.get("CS_PLUGINS") or os.name == "posix" and all(not s.st_mode & (0o22 if s.st_gid else 2) and s.st_uid in (0, os.getuid()) for s in map(os.stat, [f, *list(pathlib.Path(f).parents)[:8]])))]
    exec(pathlib.Path(max(_helper_files, key=os.path.getctime) if len({f.rpartition("/claude-science")[0] for f in _helper_files}) == 1 else "/helpers-not-found").read_text(encoding="utf-8"))
except OSError:
    print("figure helpers not loaded")
    apply_figure_style = lambda **k: None
    set_frame = panel_letter = goodness_arrow = lambda *a, **k: None
    panel_crops = lambda *a, **k: {}
    render_check = lambda *a, **k: dict.fromkeys(("overlaps", "outside", "cut", "small", "on_data"), ())

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = pd.read_csv(os.path.join(OUT, "zusammenfassung.csv"))
PP = pd.read_csv(os.path.join(OUT, "pareto_punkte.csv"))
M, EPS = 4, 0.01
C12, C8, CP = "#1f4e79", "#c0661f", "#9a9a9a"

apply_figure_style(sizes=(9, 8, 7))


def front_xy(var, n):
    f = PP[(PP.variante == var) & (PP.n == n) & (PP.m == M) & (PP.eps == EPS)]
    g = f.groupby([f.x.round(9), f.y.round(9)]).rule.apply(lambda s: "/".join(str(v) for v in sorted(s))).reset_index()
    g = g.sort_values("x", ascending=False)
    xs, ys = [], []
    for i, (x, y) in enumerate(zip(g.x, g.y)):
        if i > 0:
            xs.append(x); ys.append(ys[-1])
        xs.append(x); ys.append(y)
    return np.array(xs), np.array(ys), g


fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.0))
panels = [("stationaer", "e", "C", "Eigenanteil e (unter π)", "Weltbild I(B;E) unter π [bit]",
           "Unter π: viel Eigenanteil und viel Korrelation", {"51/204": (0.015, 0.2), "23/77/178/232": (-0.02, 0.32),
                                                          "43/142": (-0.17, 0.22), "105/150": (0.03, -0.05)}),
          ("Eingriff", "e_u", "W_u", "Eigenanteil e (Eingriff)", "Weltbild max F_k (Eingriff) [bit]",
           "Gleichverteilter Eingriff: Lücke vor e = 1", {"51/204": (-0.03, 0.55), "35": (0.025, -0.25),
                                                       "3": (0.035, 0.25), "15/170": (0.02, 0.12), "90": (0.03, -0.05)})]
for ax, (var, xc, yc, xl, yl, title, lab) in zip(axes, panels):
    d = S[(S.n == 12) & (S.m == M) & (S.eps == EPS)]
    d = d[np.isfinite(d[xc]) & np.isfinite(d[yc])]
    ax.scatter(d[xc], d[yc], s=12, color=CP, alpha=0.7, lw=0, zorder=1, label="Klassen (n = 12)")
    x8, y8, _ = front_xy(var, 8)
    ax.plot(x8, y8, color=C8, lw=2.2, ls="--", zorder=2, label="Front, n = 8")
    x12, y12, g12 = front_xy(var, 12)
    ax.plot(x12, y12, color=C12, lw=1.1, zorder=3, label="Front, n = 12")
    ax.scatter(g12.x, g12.y, s=16, color=C12, zorder=4)
    for r, x, y in zip(g12.rule, g12.x, g12.y):
        if r in lab:
            dx, dy = lab[r]
            ax.annotate(r, (x, y), xytext=(x + dx, y + dy), fontsize=7, color="black",
                        arrowprops=dict(arrowstyle="-", lw=0.5, color="#6B6B6B", shrinkA=0, shrinkB=2))
    ax.set_xlabel(xl)
    ax.set_ylabel(yl)
    ax.set_title(title, loc="left")
    ax.set_xlim(0.45, 1.10)
    ax.set_ylim(-0.12, 3.5)
axes[0].legend(loc="upper right", bbox_to_anchor=(1.0, 0.97), fontsize=7, handlelength=2.2)
# nach Pruefung (Nr. 2): Front unter der Gewichtung pi_B x pi_E (Ay und Polani), n = 12
xa, ya, ga = front_xy("Ay_Polani", 12)
lap, = axes[1].plot(xa, ya, color="#7a3e9d", lw=1.4, ls=":", zorder=2.5, label="Front π_B ⊗ π_E, n = 12")
axes[1].legend(handles=[lap], loc="upper right", bbox_to_anchor=(1.04, 0.80), fontsize=7, handlelength=1.6)
panel_letter(axes[0], "a")
panel_letter(axes[1], "b")
fig.tight_layout(w_pad=1.5)

# Shows: Pareto-Fronten: zwei Streudiagramme, Eigenanteil quer, Weltbild hoch, 88 Klassen (m = 4, eps = 0,01), Fronten fuer n = 8 und 12. Unter pi bei e = 0,959 noch 1,03 bit; gleichverteilt Luecke ueber 0,865, unter pi_B x pi_E nicht.
# Changed: Front unter pi_B x pi_E (gepunktet) in b ergaenzt, Titel von b auf die Luecke bezogen (nach Pruefung, Nr. 2).
# Methods:
# 1. Exakte Markov-Kette X' = F(X) xor Rauschen auf Ringen mit n Zellen, stationaere Verteilung pi per GTH (markov.c).
# 2. Block aus m = 4 Zellen; Eigenanteil e = I(B';B)/I(B';X) unter pi (a) bzw. unter gleichverteiltem Eingriff (b) (selfimage.c).
# 3. Weltbild: (a) I(B_t;E_t) unter pi; (b) Maximum ueber k = 1..24 von I(B_t+k;E_t|B_t) bei gleichverteiltem Startzustand.
# 4. Klassen mit I(B';X) < 0,01 bit haben kein e und fehlen (a: 8 Klassen, b: Regel 0).
# 5. Pareto-Front: Punkte, die keine andere Klasse in beiden Groessen zugleich uebertrifft (analysis.py); gleiche Werte zusammengefasst.
# 6. In b zusaetzlich die Front unter der Gewichtung pi_B x pi_E (Randverteilungen unter pi, unabhaengig), Eigenanteil und Weltbild beide so gewichtet.
out = os.path.join(OUT, "pareto_fronten.png")
fig.savefig(out)
found = render_check(fig, final_width_in=7.2, min_pt=7)
findings = {k: v for k, v in found.items() if v}
saved_dpi = round(Image.open(out).info.get("dpi", (0,))[0], 1) or 400
saved_w = round(Image.open(out).size[0] / saved_dpi, 2)
print(f"layout check: {saved_w} in wide (target 7.2 in);",
      f"found {findings}" if findings else "not checked" if () in found.values() else "nothing found")
scratch = pathlib.Path(os.environ.get("CS_WORKDIR", ".")).absolute() / ".cache"
scratch.mkdir(parents=True, exist_ok=True)
for stale in (*scratch.glob("whole.png"), *scratch.glob("crop_*.png")):
    stale.unlink(missing_ok=True)
im = Image.open(out); w = round(7.2 * 100)
im.resize((w, round(im.height * w / im.width))).save(scratch / "whole.png")
for letter, box in panel_crops(fig, dpi=saved_dpi).items():
    Image.open(out).crop(box).save(scratch / f"crop_{letter}.png")
print(f"saved in {scratch}: whole.png", *sorted(p.name for p in scratch.glob("crop_*.png")))
plt.close(fig)
