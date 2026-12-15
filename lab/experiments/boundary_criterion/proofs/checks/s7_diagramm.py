# Werte fuer das Diagramm zu Satz 7.2 (in der Notiz Satz 9): Eigenanteil e(S) gegen Kopplung c.
# Kern wie in s7_stetigkeit.py, Teil 3: Zustand x = (s, e), P(s'=1 | s, e) = 1/4 + s/2 + c(2e-1)/8,
# e behaelt seinen Wert mit Wahrscheinlichkeit 3/4, s' und e' bedingt unabhaengig.
# e(S) = I(S'; S) / I(S'; X) unter der stationaeren Verteilung.
# Aufruf: python3 s7_diagramm.py  ->  schreibt eigenanteil_kopplung.csv (41 Werte, c = 0, 0.025, ..., 1)
import csv
import numpy as np


def kernel(c):
    K = np.zeros((4, 4))
    for s in (0, 1):
        for e in (0, 1):
            p1 = 0.25 + s / 2 + c * (2 * e - 1) / 8
            for s2 in (0, 1):
                ps = p1 if s2 == 1 else 1 - p1
                for e2 in (0, 1):
                    pe = 0.75 if e2 == e else 0.25
                    K[2 * s + e, 2 * s2 + e2] = ps * pe
    return K


def stationary(K):
    w, v = np.linalg.eig(K.T)
    p = np.real(v[:, np.argmin(abs(w - 1))])
    return p / p.sum()


def H(p):
    p = np.asarray(p, float).ravel()
    p = p[p > 0]
    return -(p * np.log2(p)).sum()


def eigenanteil(c):
    K = kernel(c)
    pi = stationary(K)
    J = np.zeros((4, 2))                      # gemeinsame Verteilung von X = (s, e) und S'
    for x in range(4):
        for x2 in range(4):
            J[x, x2 // 2] += pi[x] * K[x, x2]
    I_SX = H(J.sum(1)) + H(J.sum(0)) - H(J)   # I(S'; X)
    JS = np.zeros((2, 2))
    for x in range(4):
        JS[x // 2] += J[x]
    I_SS = H(JS.sum(1)) + H(JS.sum(0)) - H(JS)  # I(S'; S)
    return I_SS / I_SX


if __name__ == "__main__":
    bekannt = {0: 1.0, 0.001: 0.99999968, 0.01: 0.99996815, 0.1: 0.99682968,
               0.25: 0.98066088, 0.5: 0.92875100, 1: 0.78335538}
    for c, wert in bekannt.items():
        assert abs(eigenanteil(c) - wert) < 5e-9, (c, eigenanteil(c), wert)
    with open("eigenanteil_kopplung.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["c", "e"])
        w.writerows((round(i * 0.025, 3), round(eigenanteil(i * 0.025), 5)) for i in range(41))
    print("sieben Vergleichswerte stimmen; eigenanteil_kopplung.csv geschrieben")
