"""common.py -- shared definitions: the 88 classes, rule properties, paths.

Rule numbers after Wolfram: f(l, c, r) is bit 4l + 2c + r of the rule number, l is the left neighbour (cell i-1).
Classes under reflection f(r, c, l) and complement 1 - f(1-l, 1-c, 1-r); the representative is the smallest number
(the convention of the two earlier studies).
"""
import math
import os

CODE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(CODE)
CACHE = os.path.join(OUT, 'pi_cache')
PROF = os.path.join(OUT, 'profile')
PARTS = os.path.join(PROF, 'parts')
SCRATCH = os.path.join(OUT, 'logs', 'scratch')      # temporary files of the checks (removed after use)
REPO = os.path.abspath(os.path.join(OUT, '..', '..', '..', '..'))   # the repository; two earlier studies are read from it
EPS = [0.001, 0.01, 0.1]
NS = [6, 7, 8, 9, 10, 11, 12]
MS = [2, 3]
K = 24


def f(rule, l, c, r):
    return (rule >> (4 * l + 2 * c + r)) & 1


def reflect(rule):
    return sum(f(rule, r, c, l) << (4 * l + 2 * c + r) for l in (0, 1) for c in (0, 1) for r in (0, 1))


def complement(rule):
    return sum((1 - f(rule, 1 - l, 1 - c, 1 - r)) << (4 * l + 2 * c + r) for l in (0, 1) for c in (0, 1) for r in (0, 1))


def members(rule):
    return sorted({rule, reflect(rule), complement(rule), reflect(complement(rule))})


def reps():
    return sorted({min(members(r)) for r in range(256)})


def lam_l(rule):
    """share of the four pairs (c, r) in which f depends on the left neighbour"""
    return sum(f(rule, 0, c, r) != f(rule, 1, c, r) for c in (0, 1) for r in (0, 1)) / 4


def lam_r(rule):
    """share of the four pairs (l, c) in which f depends on the right neighbour"""
    return sum(f(rule, l, c, 0) != f(rule, l, c, 1) for l in (0, 1) for c in (0, 1)) / 4


def lam_c(rule):
    return sum(f(rule, l, 0, r) != f(rule, l, 1, r) for l in (0, 1) for r in (0, 1)) / 4


def kind(rule):
    """'sealed' (no neighbour), 'one-sided' (exactly one neighbour), 'two-sided' (both)"""
    a, b = lam_l(rule) > 0, lam_r(rule) > 0
    return 'two-sided' if (a and b) else ('one-sided' if (a or b) else 'sealed')


def additive(rule):
    """f is affine over GF(2): f = a0 + al*l + ac*c + ar*r"""
    a0 = f(rule, 0, 0, 0)
    al, ac, ar = f(rule, 1, 0, 0) ^ a0, f(rule, 0, 1, 0) ^ a0, f(rule, 0, 0, 1) ^ a0
    return all(f(rule, l, c, r) == a0 ^ (al & l) ^ (ac & c) ^ (ar & r) for l in (0, 1) for c in (0, 1) for r in (0, 1))


def h2(p):
    return 0.0 if p <= 0 or p >= 1 else -(p * math.log2(p) + (1 - p) * math.log2(1 - p))


def eps_k(eps, k):
    """flip probability of a cell after k independent noise steps"""
    return (1 - (1 - 2 * eps) ** k) / 2


def pi_file(rule, n, eps):
    return os.path.join(CACHE, f'pi_r{rule}_n{n}_e{eps:.6g}.bin')


TWO_PHASE = [23, 77, 178, 232]
SEALED = [0, 51, 204]

if __name__ == '__main__':
    R = reps()
    print(len(R), R)
    print('one-sided:', [r for r in R if kind(r) == 'one-sided'])
    print('sealed:', [r for r in R if kind(r) == 'sealed'])
    print('two-sided:', sum(kind(r) == 'two-sided' for r in R))
    print('additive:', [r for r in R if additive(r)])
    print('left-permutive only:', [r for r in R if lam_l(r) == 1 and lam_r(r) < 1],
          'right-permutive only:', [r for r in R if lam_r(r) == 1 and lam_l(r) < 1],
          'both:', [r for r in R if lam_r(r) == 1 and lam_l(r) == 1])
