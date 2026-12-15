"""Pruefer, Regel 37: Eindringtiefe von Wellenzuegen (504 Zellen, alle Rotationen) in verschiedene
Hintergruende (alle Phasen), exakt im Lichtkegel (endliches Segment, schrumpft je Schritt), T = 600.
Referenz: derselbe Hintergrund ohne Welle. Tiefe = groesster Abstand (in Zellen ab der Grenze) einer
Zelle, die je von der Referenz abweicht."""
import numpy as np
tab = np.array([(37 >> i) & 1 for i in range(8)], dtype=np.uint8)
def step_open(seg): return tab[4 * seg[:-2] + 2 * seg[1:-1] + seg[2:]]
def s2a(s): return np.array([1 if c == '#' else 0 for c in s], dtype=np.uint8)
waves = {'W21': '###.#.#.....#...####.', 'W11': '##....####.', 'W17': '#.#.#.....#....##', 'W7a': '##.#...', 'W7b': '#.##...'}
bgs = {'zeros': '.', 'ones': '#', 'stripe6': '##....', 'stripe6b': '.##...', 'p3': '..#', 'p3b': '.##'}
T = 600; Lw = 504; Rb = 1300
for bn, bp in bgs.items():
    for wn, wp in waves.items():
        best = 0
        for rot in range(len(wp)):
            for boff in range(len(bp)):
                pat = wp[rot:] + wp[:rot]
                left = np.concatenate([s2a(pat)] * (Lw // len(wp) + 1))[:Lw]
                bg = np.array([1 if bp[(j + boff) % len(bp)] == '#' else 0 for j in range(Lw + Rb)], dtype=np.uint8)
                a = bg.copy(); a[:Lw] = left; b = bg.copy(); d = 0
                for t in range(1, T + 1):
                    a = step_open(a); b = step_open(b)
                    lo = Lw - t; hi = Lw + Rb - T - t
                    dev = np.nonzero(a[lo:hi] != b[lo:hi])[0]
                    if len(dev): d = max(d, dev.max() + 1)
                best = max(best, d)
        print(f'{wn:4s} in {bn:8s}: Tiefe {best}')
