"""Simulation scripts that once crashed before producing any output, or drew values that were no solution."""

import importlib.util
import os
from pathlib import Path
import subprocess
import sys
import warnings

import numpy as np
import pytest


ROOT = Path(__file__).resolve().parents[1]
SOCIAL = ROOT / "simulation-models/social-computation"
PLANETARY_VETO = ROOT / "simulation-models/alignment-and-veto/planetary-veto/planetary_veto_simulation.py"


def load(path):
    spec = importlib.util.spec_from_file_location(f"entry_point_{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_latent_introspective_societies_can_be_built_and_stepped():
    sim = load(SOCIAL / "latent-introspective-society/latent_introspective_society.py")
    np.random.seed(0)
    society = sim.Society("mixed", 7, 3)
    for _ in range(20):
        society.step()
    assert len(society.agents) == 10
    assert len(society.resources) == sim.NUM_RESOURCES


@pytest.mark.parametrize("length", [5, 6, 50])
def test_lag_correlation_accepts_series_shorter_than_the_lag_window(length):
    demo = load(SOCIAL / "nested-emergence-demo/nested_emergence_demo.py")
    series = np.random.default_rng(1).normal(size=length)
    lags, corrs = demo.lag_correlation(series, series, 120)
    assert corrs[lags == 0][0] == pytest.approx(1.0)
    assert not corrs[np.abs(lags) > length - 5].any()


def test_positive_lag_means_the_first_series_leads():
    demo = load(SOCIAL / "nested-emergence-demo/nested_emergence_demo.py")
    a = np.random.default_rng(2).normal(size=400)
    lags, corrs = demo.lag_correlation(a, np.roll(a, 7), 20)
    assert lags[np.argmax(corrs)] == 7


def test_triage_utility_accepts_arrays_and_finds_the_known_optimum():
    triage = load(SOCIAL / "political-utility-formalization/triage_utility.py")
    lives = np.linspace(0, 100, 10001)
    economy = np.sqrt(100**2 - lives**2)
    # On the quarter circle the optimum of a*log(E) + b*log(L) is L = 100*sqrt(b/(a+b)).
    best = lives[np.argmax(triage.state_utility(economy, lives, 0.8, 0.2))]
    assert best == pytest.approx(100 * np.sqrt(0.2), abs=0.02)


def test_planetary_veto_stays_a_solution_after_the_collapse():
    veto = load(PLANETARY_VETO)
    t = np.linspace(0, 150, 1000)
    for seed in range(30):
        for scenario in ("unregulated", "semantic", "biological_veto"):
            np.random.seed(seed)
            veto.GROWTH_RATES = np.random.uniform(0.08, 0.15, veto.N_AGENTS)
            with warnings.catch_warnings():
                # odeint only warns when it gives up; the rows it has not reached are then uninitialised memory.
                warnings.simplefilter("error")
                utility, substrate, _ = veto.run_scenario(scenario, t)
            assert substrate.min() == substrate[-1] == 0.0
            assert substrate.max() == 1.0
            assert utility.sum(axis=1).max() < veto.K_MAX_AGENT


def test_planetary_veto_draws_the_same_growth_rates_in_every_run():
    np.testing.assert_array_equal(load(PLANETARY_VETO).GROWTH_RATES, load(PLANETARY_VETO).GROWTH_RATES)


@pytest.mark.parametrize(
    "script",
    [
        SOCIAL / "political-utility-formalization/instrumental_convergence.py",
        ROOT / "lab/benchmarks/minimal_teo_benchmark.py",
    ],
    ids=lambda path: path.stem,
)
def test_scripts_find_the_lab_core_package(script, tmp_path):
    # From an unrelated directory, so that only the script's own path setup can help.
    result = subprocess.run(
        [sys.executable, str(script)],
        cwd=tmp_path,
        env={**os.environ, "MPLBACKEND": "Agg"},
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert result.returncode == 0, result.stderr
