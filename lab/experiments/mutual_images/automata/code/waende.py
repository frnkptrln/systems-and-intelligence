"""waende.py -- privacy without noise and walls: second implementation and comparison with the proved wall words.

For the 39 wall classes (and, for the counts only, all 88 classes) on rings of n = 12 (and 10, 11) cells:
 * the trajectory classes of the observer block are recomputed in numpy (partition refinement, independent of privat.c)
   and the numbers of private states are compared with privat_ohne_rauschen.csv;
 * a rest state r is called "walled" if each of the two gaps between the blocks contains an occurrence of a proved wall
   word that lies entirely inside the gap (pairs (word, column) proved in the boundary-criterion study,
   prove_m6_T8_reps.csv, words up to length 6).  By the definition of a wall, a walled rest state must be private for
   every content of both blocks; this is checked (violations must be 0).
Output: privat_waende.csv with one row per rule, n, m, d (arrangement, d <= d'):
   lit, groups, private_21, private_12 (numbers of private states (b1, r) per direction), rests, private_rests_21,
   private_rests_12, walled_rests, violations, agree_with_privat_c
usage: python3 waende.py
"""
import os

import numpy as np
import pandas as pd

import common as c


def step(rule, n):
    x = np.arange(1 << n)
    y = np.zeros_like(x)
    for i in range(n):
        y |= ((rule >> (4 * ((x >> ((i - 1) % n)) & 1) + 2 * ((x >> i) & 1) + ((x >> ((i + 1) % n)) & 1))) & 1) << i
    return y


def traj_classes(rule, n, m):
    N = 1 << n
    F = step(rule, n)
    cls = np.arange(N) & ((1 << m) - 1)
    cnt = 1 << m
    while True:
        key = cls.astype(np.int64) * N + cls[F]
        _, new = np.unique(key, return_inverse=True)
        k = int(new.max()) + 1
        cls = new
        if k == cnt:
            return cls
        cnt = k


def wall_words(rule):
    d = pd.read_csv(os.path.join(c.REPO, 'lab/experiments/boundary_criterion/automata/prove_m6_T8_reps.csv'),
                    dtype={'word': str, 'col_seq': str})
    p = d[(d.rule == rule) & (d.proof != '-')]
    return sorted(set(p.word))


def has_word(bits, words):
    s = ''.join(str(b) for b in bits)          # left to right = increasing cell index
    return any(w in s for w in words)


if __name__ == '__main__':
    K = pd.read_csv(os.path.join(c.REPO, 'lab/experiments/boundary_criterion/automata/klassen_88.csv'))
    lit = dict(zip(K.Klasse, K.Lit))
    PC = pd.read_csv(os.path.join(c.OUT, 'privat_ohne_rauschen.csv')).set_index(['rule', 'n', 'm', 'g'])
    rows = []
    for n in (10, 11, 12):
        for m in (2, 3):
            M, D, NR = 1 << m, n - 2 * m, 1 << (n - 2 * m)
            for rule in c.reps():
                cls = traj_classes(rule, n, m)
                words = wall_words(rule) if lit[rule] in ('K1', 'K2') else []
                priv = {}
                for g in range(D + 1):
                    b1, r = np.meshgrid(np.arange(M), np.arange(NR), indexing='ij')
                    base = b1 | ((r & ((1 << g) - 1)) << m) | ((r >> g) << (2 * m + g))
                    same = np.ones(base.shape, dtype=bool)
                    for b2 in range(1, M):
                        same &= cls[base | (b2 << (m + g))] == cls[base]
                    priv[g] = same                       # [b1, r]
                for d in range(0, D // 2 + 1):
                    # arrangement d: right gap of O has d cells (rest bits 0..d-1), left gap d' cells (rest bits d..D-1)
                    walled = np.zeros(NR, dtype=bool)
                    if words:
                        for r in range(NR):
                            right = [(r >> j) & 1 for j in range(d)]
                            left = [(r >> j) & 1 for j in range(d, D)]
                            walled[r] = has_word(right, words) and has_word(left, words)
                    p21, p12 = priv[d], priv[D - d]
                    pr21, pr12 = p21.all(axis=0), p12.all(axis=0)
                    # violations: walled rest states that are not private (direction 21; direction 12 uses the mirrored
                    # indexing of the rest, so it is checked through its own count below)
                    viol = int((walled & ~pr21).sum())
                    # direction 12: rest index of S(D-d) seen from O: right gap has D-d cells, left gap d cells
                    walled12 = np.zeros(NR, dtype=bool)
                    if words:
                        for r in range(NR):
                            right = [(r >> j) & 1 for j in range(D - d)]
                            left = [(r >> j) & 1 for j in range(D - d, D)]
                            walled12[r] = has_word(right, words) and has_word(left, words)
                    viol += int((walled12 & ~pr12).sum())
                    agree = (int(p21.sum()) == PC.loc[(rule, n, m, d), 'private_groups']
                             and int(p12.sum()) == PC.loc[(rule, n, m, D - d), 'private_groups']
                             and int(pr21.sum()) == PC.loc[(rule, n, m, d), 'private_rests']
                             and int(pr12.sum()) == PC.loc[(rule, n, m, D - d), 'private_rests'])
                    rows.append(dict(rule=rule, n=n, m=m, d=d, dprime=D - d, lit=lit[rule], groups=M * NR,
                                     private_21=int(p21.sum()), private_12=int(p12.sum()), rests=NR,
                                     private_rests_21=int(pr21.sum()), private_rests_12=int(pr12.sum()),
                                     walled_rests=int(walled.sum()), violations=viol, agree_with_privat_c=int(agree)))
        print('n', n, 'done', flush=True)
    W = pd.DataFrame(rows)
    W.to_csv(os.path.join(c.OUT, 'privat_waende.csv'), index=False)
    print(len(W), 'rows; agreement with privat.c in', int(W.agree_with_privat_c.sum()), 'rows; violations', int(W.violations.sum()))
