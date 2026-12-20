"""sofic_front.py -- exakter Beweis einer Eindringtiefen-Schranke ueber reguläre Sprachen.

X_0 = alle Konfigurationen mit x_i = bg fuer i >= 0 (homogener Bereich rechts), beliebig links.
L_t = Sprache der Woerter u_0 u_1 ... mit u_k = x_{D-k}(t), x in F^t(X_0) (von Position D nach links gelesen).
Das Bild einer regulären Sprache unter einem Gleitblockcode ist regulär; L_{t+1} wird exakt aus L_t
konstruiert (NEA mit einem Symbol Vorschau, Potenzmengenkonstruktion, Minimierung nach Moore).
Annahme: x_{D+1}(t) = bg(t). Sie ist per Induktion gedeckt, solange alle Woerter in L_t an Position D
(erstes Symbol) den Hintergrund tragen. Wiederholt sich die Folge der minimalen Automaten (bis auf
Isomorphie), gilt die Schranke fuer alle Zeiten. Keine Ueberapproximation: L_t ist exakt.
"""
import sys


def make_f(rule):
    return lambda a, b, c: (rule >> (4 * a + 2 * b + c)) & 1


def minimize(n, start, trans):
    """trans[q] = (succ0 or -1, succ1 or -1); alle Zustaende akzeptierend, -1 = tot. Moore-Verfeinerung.
    Rueckgabe kanonische Form (Tupel) und Uebergaenge."""
    # nur erreichbare
    reach = {start}; stack = [start]
    while stack:
        q = stack.pop()
        for s in trans[q]:
            if s >= 0 and s not in reach:
                reach.add(s); stack.append(s)
    states = sorted(reach)
    part = {q: 0 for q in states}
    while True:
        sig = {}
        newpart = {}
        for q in states:
            key = (part[q],) + tuple(part[s] if s >= 0 else -1 for s in trans[q])
            if key not in sig:
                sig[key] = len(sig)
            newpart[q] = sig[key]
        if len(set(newpart.values())) == len(set(part.values())):
            part = newpart
            break
        part = newpart
    # kanonische Nummerierung per BFS ab Start
    cls_trans = {}
    for q in states:
        cls_trans[part[q]] = tuple(part[s] if s >= 0 else -1 for s in trans[q])
    order = {part[start]: 0}; queue = [part[start]]
    while queue:
        c = queue.pop(0)
        for s in cls_trans[c]:
            if s >= 0 and s not in order:
                order[s] = len(order); queue.append(s)
    canon = tuple(tuple(order[s] if s >= 0 else -1 for s in cls_trans[c]) for c in sorted(order, key=lambda z: order[z]))
    return canon


def initial_dfa(bg, D):
    # Zustaende 0..D: muessen bg lesen; Zustand D+1: beliebig
    trans = []
    for k in range(D + 1):
        t = [-1, -1]; t[bg] = k + 1
        trans.append(tuple(t))
    trans.append((D + 1, D + 1))
    return tuple(trans)


def image(dfa, f, bgt):
    """dfa: kanonisch (Zustand 0 = Start). Liefert kanonischen DFA fuer das Bild."""
    # NEA-Zustand: (q, w_prev, w_cur) ; q = DFA-Zustand nach Lesen von w_0..w_cur
    init = set()
    for w0 in (0, 1):
        q1 = dfa[0][w0]
        if q1 >= 0:
            init.add((q1, bgt, w0))
    start = frozenset(init)
    idx = {start: 0}; trans = []; queue = [start]
    while queue:
        S = queue.pop(0)
        row = []
        for v in (0, 1):
            T = set()
            for (q, wp, wc) in S:
                for wn in (0, 1):
                    q2 = dfa[q][wn]
                    if q2 >= 0 and f(wn, wc, wp) == v:
                        T.add((q2, wc, wn))
            if T:
                T = frozenset(T)
                if T not in idx:
                    idx[T] = len(idx); queue.append(T)
                row.append(idx[T])
            else:
                row.append(-1)
        trans.append(tuple(row))
    return minimize(len(trans), 0, trans)


def depth_ok(dfa, bgt, nreq):
    """Alle Woerter muessen in den ersten nreq Symbolen bg tragen (Positionen D, D-1, ..., D-nreq+1)."""
    q = 0
    for _ in range(nreq):
        if dfa[q][1 - bgt] >= 0:
            return False
        q = dfa[q][bgt]
        if q < 0:
            return False
    return True


def max_dev_depth(dfa, bgt, D):
    """kleinste Anzahl k fuehrender bg-Symbole, nach der eine Abweichung moeglich ist -> Tiefe D-k."""
    q = 0
    for k in range(D + 1):
        if dfa[q][1 - bgt] >= 0:
            return D - k
        q = dfa[q][bgt]
    return -1


def run(rule, bg0, D, tmax=400, verbose=True):
    f = make_f(rule)
    bg = [bg0]
    for _ in range(tmax + 2):
        b = bg[-1]; bg.append(f(b, b, b))
    dfa = initial_dfa(bg0, D)
    seen = {(dfa, 0): 0}
    bper = 1 if bg[1] == bg[0] else 2
    maxdepth = max_dev_depth(dfa, bg[0], D)
    for t in range(tmax):
        if max_dev_depth(dfa, bg[t], D) >= D:
            return dict(rule=rule, bg=bg0, D=D, t=t, status='FAILED: depth reaches D', maxdepth=D)
        dfa = image(dfa, f, bg[t])
        md = max_dev_depth(dfa, bg[t + 1], D)
        maxdepth = max(maxdepth, md)
        key = (dfa, (t + 1) % bper)
        if verbose and (t < 10 or t % 10 == 0):
            print(f't={t+1} states={len(dfa)} maxdepth_now={md}', flush=True)
        if key in seen:
            return dict(rule=rule, bg=bg0, D=D, t=t + 1, cycle_from=seen[key], status='PROVED' if maxdepth < D else 'FAILED',
                        maxdepth=maxdepth, states=len(dfa))
        seen[key] = t + 1
        if len(dfa) > 20000:
            return dict(rule=rule, bg=bg0, D=D, t=t + 1, status='ABORT: automaton too large', maxdepth=maxdepth, states=len(dfa))
    return dict(rule=rule, bg=bg0, D=D, t=tmax, status='UNRESOLVED (no repetition)', maxdepth=maxdepth, states=len(dfa))


if __name__ == '__main__':
    rule, bg0, D = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    print(run(rule, bg0, D))
