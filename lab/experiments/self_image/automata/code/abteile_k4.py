"""abteile_k4.py -- Teil 5: Abteile zwischen Waenden tragen unter Eingriff kein Bild der Umgebung.

Fuer alle 39 Wandklassen, Ringe n = 10, 11, 12 und Abteile aus m = 2, 3, 4 Zellen wird ein Abteil fest
platziert: Block B = Zellen 0..m-1, linke Wand in Zelle n-1, rechte Wand in Zelle m. Die Wandwoerter stammen
aus dem Bericht (prove_m6_T8_reps.csv, bewiesene Paare (Wort, Wandspalte) bis Laenge 6):
  links:  das kuerzeste Wort, dessen Wandspalte sein letztes Zeichen ist (liegt ganz links der Wand),
  rechts: das kuerzeste Wort, dessen Wandspalte sein erstes Zeichen ist (liegt ganz rechts der Wand);
  gibt es keins (Regel 33), das kuerzeste bewiesene Wort ueberhaupt; es reicht dann in B hinein.
Gleich lange Kandidaten: das lexikographisch kleinste Wort.
O = Zellen ausserhalb von B und den Woertern.

Aufruf von `abteil` (C) mit eps = 0 (deterministische Pruefung bis Kdet = 2^n Schritte) und mit
eps in {0.001, 0.01, 0.1} (stationaeres pi aus pi_cache bzw. dem Bericht fuer n = 12).
Ausgabe: lab/experiments/self_image/automata/abteile_k4.csv (eine Zeile je Regel, n, m, eps),
         lab/experiments/self_image/automata/profile/abteile_k4_k.csv (je Horizont k).
"""
import io
import os
import subprocess
import sys
import time

import pandas as pd

CODE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(CODE)
sys.path.insert(0, CODE)
import pi_compute as pc  # noqa: E402

SCOLS = ['tag', 'rule', 'n', 'm', 'eps', 'nA', 'nO', 'nBfree', 'status', 'viol_det', 'viol_wall', 'P_A', 'I_BO_A',
         'I_BE', 'H_B_A', 'maxD', 'maxF', 'maxL']
KCOLS = ['tag', 'rule', 'n', 'm', 'eps', 'k', 'D_A', 'F_A', 'L_A']


def wall_words():
    d = pd.read_csv(os.path.join(os.path.dirname(os.path.dirname(OUT)), 'boundary_criterion', 'automata', 'prove_m6_T8_reps.csv'), dtype={'word': str, 'col_seq': str})
    p = d[d.proof != '-']
    out = {}
    for r in sorted(p.rule.unique()):
        q = p[p.rule == r]
        left = q[q.col == q.m - 1].sort_values(['m', 'word'])
        right = q[q.col == 0].sort_values(['m', 'word'])
        anyw = q.sort_values(['m', 'word', 'col'])
        L = (left.iloc[0].word, int(left.iloc[0].col)) if len(left) else (anyw.iloc[0].word, int(anyw.iloc[0].col))
        R = (right.iloc[0].word, int(right.iloc[0].col)) if len(right) else (anyw.iloc[0].word, int(anyw.iloc[0].col))
        out[int(r)] = (L, R)
    return out


def run(rule, n, m, L, R, eps, K=24):
    pif = '-' if eps == 0 else pc.pi_path(rule, n, eps)
    cmd = [os.path.join(CODE, 'abteil'), str(rule), str(n), str(m), L[0], str(L[1]), R[0], str(R[1]),
           repr(float(eps)), pif, str(K), str(1 << n)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)
    S, Kr = [], []
    for ln in r.stdout.splitlines():
        if ln.startswith('S,'):
            S.append(ln.split(','))
        elif ln.startswith('K,'):
            Kr.append(ln.split(','))
    return S, Kr


if __name__ == '__main__':
    t0 = time.time()
    W = wall_words()
    srows, krows = [], []
    for rule, (L, R) in W.items():
        for n in (10, 11, 12):
            for m in (2, 3, 4):
                for eps in (0.0, 0.001, 0.01, 0.1):
                    S, Kr = run(rule, n, m, L, R, eps)
                    for s in S:
                        rec = dict(zip(SCOLS, s))
                        rec.update(Lword=L[0], Lcol=L[1], Rword=R[0], Rcol=R[1])
                        srows.append(rec)
                    for k in Kr:
                        krows.append(dict(zip(KCOLS, k)))
        print(rule, f'{time.time() - t0:.1f}s', flush=True)
    S = pd.DataFrame(srows).drop(columns='tag')
    Kd = pd.DataFrame(krows).drop(columns='tag')
    S.to_csv(os.path.join(OUT, 'abteile_k4.csv'), index=False)
    os.makedirs(os.path.join(OUT, 'profile'), exist_ok=True)
    Kd.to_csv(os.path.join(OUT, 'profile', 'abteile_k4_k.csv'), index=False)
    print('fertig', len(S), len(Kd), f'{time.time() - t0:.1f}s')
