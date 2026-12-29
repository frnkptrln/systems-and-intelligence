"""Which differences in a graph can reach the site of a single pulse?

Run with python -m lab.experiments.identity_abduction.local_echo
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product
from typing import Callable

import numpy as np

from .identity_checks import CYCLE_6, TWO_TRIANGLES


def complement(graph: np.ndarray) -> np.ndarray:
    return 1 - graph - np.eye(len(graph), dtype=int)


BIPARTITE = complement(TWO_TRIANGLES)
PRISM = complement(CYCLE_6)
RULES = tuple(f"{i:04b}" for i in range(16))
View = tuple[int, int]  # current bit, number of active neighbours
Readout = Callable[[View], object]


def own(view: View) -> int:
    return view[0]


def agreement(view: View) -> int:
    bit, count = view
    return int(count > 0 if bit else count < 3)


@dataclass(frozen=True)
class Orbit:
    views: tuple[View, ...]
    loop: int  # index of the first full state on the cycle

    def advance(self, i: int) -> int:
        return i + 1 if i + 1 < len(self.views) else self.loop


def orbit(graph: np.ndarray, rule: str, root: int = 0) -> Orbit:
    """Cubic graph, one initial pulse. Only a repeated full state closes a cycle."""
    table = np.array(list(rule), dtype=int)
    bits = np.zeros(len(graph), dtype=int)
    bits[root] = 1
    seen = {}
    views = []
    while (state := bits.tobytes()) not in seen:
        seen[state] = len(views)
        counts = graph @ bits
        views.append((int(bits[root]), int(counts[root])))
        bits = table[counts]
    return Orbit(tuple(views), seen[state])


def first_difference(
    a: Orbit, b: Orbit, read: Readout, i: int = 0, j: int = 0
) -> int | None:
    """Zero-based offset from two chosen phases, or None for identical futures."""
    seen = set()
    while (i, j) not in seen:
        if read(a.views[i]) != read(b.views[j]):
            return len(seen)
        seen.add((i, j))
        i, j = a.advance(i), b.advance(j)
    return None


def window(a: Orbit, b: Orbit, read: Readout) -> int | None:
    """Shortest guaranteed sample count with unknown, independently chosen starts."""
    longest = 0
    for i, j in product(range(len(a.views)), range(len(b.views))):
        offset = first_difference(a, b, read, i, j)
        if offset is None:
            return None
        longest = max(longest, offset)
    return longest + 1


def main() -> None:
    row = "{:<4}  {:>10}  {:>11}  {:>17}  {:>17}"
    print(row.format("rule", "first(own)", "window(own)", "window(agreement)", "window(full view)"))
    for rule in RULES:
        a, b = orbit(BIPARTITE, rule), orbit(PRISM, rule)
        values = (
            first_difference(a, b, own),
            window(a, b, own),
            window(a, b, agreement),
            window(a, b, lambda view: view),
        )
        print(row.format(rule, *(x if x is not None else "-" for x in values)))


if __name__ == "__main__":
    main()
