"""Exact claims of 'A Bit at One Place' in the identity-abduction example."""

import numpy as np

from lab.experiments.identity_abduction.identity_checks import is_connected
from lab.experiments.identity_abduction.local_echo import (
    BIPARTITE, PRISM, RULES, Orbit, agreement, first_difference, orbit, own, window,
)


def test_complements_have_same_degree_and_differ_at_triangles():
    for graph, triangles in ((BIPARTITE, 0), (PRISM, 2)):
        assert is_connected(graph)
        assert np.all(graph.sum(axis=1) == 3)
        assert np.trace(graph @ graph @ graph) == 6 * triangles


def test_complete_rule_table_at_every_root():
    assert set(RULES) == {format(n, "04b") for n in range(16)}
    for rule in RULES:
        a = orbit(BIPARTITE, rule)
        b = orbit(PRISM, rule)
        for root in range(1, 6):
            assert orbit(BIPARTITE, rule, root) == a
            assert orbit(PRISM, rule, root) == b
        first = 3 if rule in {"0110", "0111", "1001"} else None
        guaranteed = 3 if rule in {"0101", "0111", "1010"} else None
        assert first_difference(a, b, own) == first
        assert window(a, b, own) == (4 if rule == "0111" else None)
        assert window(a, b, agreement) == guaranteed
        assert window(a, b, lambda view: view) == guaranteed


def test_xor_same_bit_forever_but_different_relations():
    a, b = orbit(BIPARTITE, "0101"), orbit(PRISM, "0101")
    assert first_difference(a, b, own) is None
    assert first_difference(a, b, agreement) == 2
    assert all(agreement(view) == 0 for view in a.views)
    assert b.loop == 2
    assert [agreement(view) for view in b.views] == [0, 0, 1, 1]


def test_or_four_unordered_samples_cover_every_phase():
    def zero_counts(graph, length):
        trace = orbit(graph, "0111")
        counts = set()
        for i in range(len(trace.views)):
            zeros = 0
            for _ in range(length):
                zeros += own(trace.views[i]) == 0
                i = trace.advance(i)
            counts.add(zeros)
        return counts

    assert zero_counts(BIPARTITE, 3) & zero_counts(PRISM, 3) == {1}
    assert zero_counts(BIPARTITE, 4) == {2}
    assert zero_counts(PRISM, 4) == {0, 1}


def test_onsets_can_differ_between_candidates():
    # A clock would separate opposite phases. A late observer can see either.
    a = Orbit(((0, 3), (1, 0)), 0)
    b = Orbit(((1, 0), (0, 3)), 0)
    assert first_difference(a, b, own) == 0
    assert window(a, b, own) is None
