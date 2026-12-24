"""Wie v1_zustand.py, mit Zaehlern fuer die Nachpruefung. Abschnitte 2 und 3 (und 4.3(b)) erschoepfend: Kerne {0,1/2,1} auf 3 und 4 Zustaenden,
alle geordneten Faktorpaare, Versaetze -3..3."""
import sys, time
from collections import Counter
from vt import *
def run(n):
    t0 = time.time(); P = partitions(n); N = len(P); c = Counter(); bad = Counter()
    S = np.stack([ind(p, n) for p in P]); size = np.array([max(p)+1 for p in P])
    ref = np.array([[is_fun(P[i], P[j]) for j in range(N)] for i in range(N)])   # j Vergroeberung von i
    free = np.array([[len(set(zip(P[i], P[j]))) == size[i]*size[j] for j in range(N)] for i in range(N)])
    logs = np.log2(size)
    for M, D in half_kernels(n):
        c['Kerne'] += 1; pi = np.array([float(x) for x in stat(M, D)])
        d, ph = phase(M); c['periodisch'] += d > 1
        rows = np.where(M > 0, M/D, 1); hK = float((pi*-(M/D*np.log2(rows)).sum(1)).sum())
        Pw = [np.linalg.matrix_power(M, k) for k in range(7)]
        J = {k: pi[:, None]*Pw[k]/D**k for k in range(7)}
        # A[k][i,j] gemeinsam (Y^i_{t+k}, Y^j_t); Traeger exakt aus Pw
        A, B = {}, {}
        for k in range(-6, 7):
            G = J[k].T if k >= 0 else J[-k]; Gs = (Pw[k].T if k >= 0 else Pw[-k])
            A[k] = np.einsum('ixa,xy,jyb->ijab', S, G, S, optimize=True)
            if abs(k) <= 3: B[k] = np.einsum('ixa,xy,jyb->ijab', S, Gs, S, optimize=True) > 0
        HY = np.array([H(pi@S[i]) for i in range(N)])
        L = {k: Hax(A[k])-HY[:, None] for k in A}
        LL = {k: (B[k].sum(-1) <= 1).all(-1) for k in B}
        I0 = HY[None, :]-L[0]; I0 = HY[None, :]-L[0]         # I0[i,j]=I(Y^i;Y^j)
        sl = np.array([sealed(M, p) for p in P]); ofph = np.array([is_fun(ph, p) for p in P])
        IX = np.array([H(pi@M@S[i]/D)-sum(pi[x]*H(M[x]@S[i]/D) for x in range(n)) for i in range(N)])
        selfm = {k: np.array([HY[i]-L[k][i, i] for i in range(N)]) for k in L}
        det1 = np.array([bool(LL[-1][i, i]) for i in range(N)])  # Y_{t+1} Funktion von Y_t
        for k in range(-3, 4):
            c['Tripel'] += N*N; Lk = L[k]
            bad['1.1'] += int((LL[k] != (Lk < TOL)).sum())
            bad['2.1b'] += int((Lk < HY[None, :]-HY[:, None]-TOL).sum()) + int((LL[k] & (size[:, None] < size[None, :])).sum())
            bad['2.2'] += int((selfm[k][:, None] > I0+HY[:, None]-HY[None, :]+Lk+TOL).sum())
            same = LL[k] & (size[:, None] == size[None, :])     # gleich gross + verlustfrei => Bijektion
            c['einseitig verlustfrei, gleich gross'] += int(same.sum())
            bad['2.2b nur gleiche Groesse: H gleich, Selbstgedaechtnis = I'] += int((same & ((abs(HY[:, None]-HY[None, :]) > TOL) | (abs(selfm[k][:, None]-I0) > TOL))).sum())
            c['verlustfrei'] += int(LL[k].sum())
            if k == 0:
                bad['3.1a'] += int((LL[0] != ref).sum()); c['verlustfrei k=0'] += int(LL[0].sum())
                c['freie Paare'] += int(free.sum()); bad['3.1c'] += int((LL[0] & free).sum())
            if k >= 1:
                c['verlustfrei k>=1'] += int(LL[k].sum())
                bad['2.1c'] += int((sl[:, None] & (Lk < L[0]-TOL)).sum()) + int((sl[:, None] & LL[k] & ~ref).sum())
                for i, j in zip(*np.nonzero(LL[k])):
                    if P[i] != P[j] and not det1[j]:
                        c['"news" (Def. des Textes)'] += 1; c['echt Neues (Lemma 1.4)'] += not ofph[j]
                        if ofph[j]: c['"news", aber gehaltener Teil liest nur die Phase (Rate 0)'] += 1
                        if any(LL[l][j, i] for l in range(0, 4)): c['"news" und wechselseitig verlustfrei mit l in 0..3'] += 1
                        if hK < TOL: c['"news" in deterministischer Welt'] += 1
                # 4.3(b) auch einseitig bei gleicher Groesse
                w = same & (IX[:, None] > TOL)
                e = np.divide(selfm[1], IX, out=np.zeros(N), where=IX > TOL)
                c['4.3b einseitig: Faelle'] += int(w.sum()); bad['4.3b einseitig, gleich gross'] += int((w & (e[:, None] > 1-(1-I0/HY[None, :])/k+TOL)).sum())
            for l in range(-3, 4):
                s = Lk+L[l].T; m = k+l
                f = np.array([L[m][i, i] for i in range(N)])
                bad['2.3h'] += int((s < f[:, None]-TOL).sum()+(s < f[None, :]-TOL).sum())
                mu = LL[k] & LL[l].T; q = int(mu.sum())
                if not q: continue
                c['wechselseitig'] += q
                bad['2.3a'] += int((mu & (size[:, None] != size[None, :])).sum())
                bad['2.3b'] += int((mu & (abs(selfm[k][:, None]-I0) > TOL)).sum())
                if m == 0: continue
                c['wechselseitig m!=0'] += q
                bad['2.3c'] += sum(1 for i, j in zip(*np.nonzero(mu)) if f[i] > TOL or f[j] > TOL)
                bad['2.3e aperiodisch'] += q*(d == 1)
                bad['2.3d Phase'] += int((mu & ~(ofph[:, None] & ofph[None, :])).sum()) + int((mu & (HY[:, None] > math.log2(d)+TOL)).sum())
                for i, j in zip(*np.nonzero(mu)):
                    if P[i] != P[j]:
                        c['  verschiedene Partitionen'] += 1; c['  davon h(K)>0'] += hK > TOL
                        bad['2.3f'] += bool(sl[i] or sl[j])
                    c['frei, m!=0'] += bool(free[i, j])
                    if free[i, j]: bad['Rundweg |m|>=q (freie Teile)'] += abs(m) < size[i]
                    if k == 1 and l == 1:
                        c['(1,1)'] += 1; U = [x*n+y for x, y in zip(P[i], P[j])]; u = {v: r for r, v in enumerate(sorted(set(U)))}
                        bad['2.4a'] += not sealed(M, [u[v] for v in U])
                        if free[i, j]: c['(1,1) frei'] += 1; bad['2.4b'] += not (size[i] == size[j] == 2 and d % 4 == 0)
                    if k >= 1 and l >= 1:
                        c['k,l>=1'] += 1; e = selfm[1][i]/IX[i]
                        bad['4.3b'] += abs(IX[i]-HY[i]) > TOL or e > 1-(1-I0[i, j]/HY[i])/k+TOL
    print(f'n={n}', *(f'  {a}: {b}' for a, b in c.items()), '  VERLETZUNGEN:', *(f'    {a}: {b}' for a, b in bad.items()), f'  {time.time()-t0:.0f} s', sep='\n', flush=True)
run(3); run(4)
