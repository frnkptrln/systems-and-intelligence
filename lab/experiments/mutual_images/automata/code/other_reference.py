"""other_reference.py -- how far the bound of 0.11 bit for the two-phase rules depends on the reference.

For the classes 23, 77, 178 and 232 at gap d = 1 (12 cells, m = 2, eps = 0.01) F and G stay below 0.11 bit under u and
under the product of the marginals of pi (tabellen/t07_zweiphasen.csv).  Here the observer block (cells 0, 1) and the
rest (cells 2 and 5 to 11) are set to one fixed pattern, each cell independently with probability 0.99, and the source
block (cells 3, 4) uniformly.  This is a product reference that leaves out no state.  Prints F_k and G_k in bit for
k = 1 to 6.  The counterexample comes from the independent reading of the English page of the note.

usage: python3 other_reference.py        (less than 1 s)
"""
import numpy as np

N_CELLS, EPS, P = 12, 0.01, 0.99
ONES = {23: (1, 7, 9, 11), 77: (), 178: (), 232: (0, 2, 10)}     # cells of the observer block and the rest set to 1


def entropy(p):
    p = p[p > 0]
    return -(p * np.log2(p)).sum()


def images(rule, ones, horizons=6):
    n, X = N_CELLS, np.arange(1 << N_CELLS)
    bit = lambda i: X >> (i % n) & 1
    F = sum((rule >> (4 * bit(i - 1) + 2 * bit(i) + bit(i + 1)) & 1) << i for i in range(n))
    own, source = X & 3, X >> 3 & 3
    rest = bit(2) | (X >> 5) << 1
    w = np.full(X.size, 0.25)
    for i in (0, 1, 2, 5, 6, 7, 8, 9, 10, 11):
        w = w * np.where(bit(i) == (i in ones), P, 1 - P)
    g = np.eye(4)[own]                                           # P(observer block at t + k | X_t = x), k = 0
    for k in range(1, horizons + 1):
        for i in range(n):                                       # the noise flips every cell with probability eps
            g = (1 - EPS) * g + EPS * g[X ^ (1 << i)]
        g = g[F]
        out = []
        for given in (own, own + 4 * rest):                      # F: given the own state; G: given the rest as well
            J = np.zeros((given.max() + 1, 4, 4))
            np.add.at(J, (given, source), w[:, None] * g)
            out.append(entropy(J.sum(2)) + entropy(J.sum(1)) - entropy(J) - entropy(J.sum((1, 2))))
        yield k, out[0], out[1]


if __name__ == '__main__':
    print('rule  ' + ''.join(f'k = {k}: F, G      ' for k in range(1, 7)))
    for rule, ones in ONES.items():
        print(f'{rule:4d}  ' + '  '.join(f'{f:7.4f} {g:7.4f} ' for _, f, g in images(rule, ones)))
