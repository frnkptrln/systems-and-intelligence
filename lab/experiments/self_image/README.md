# Information for S: clause 4, the self-image

**Status:** Bounded working study with proofs and exact computations, 15–16 December 2026, independently verified. Not a repository claim.
**Note:** [The Self-Image: What a Part Can Hold of the Whole It Belongs To](../../../theory/identity/the-self-image.md) states the results and what they mean. This folder holds the proofs, the cellular-automata study, both verification reports, the literature check, and the code and data behind them.

## Clause 4

The draft definition of 11 December 2026 has three clauses: effect, self-dependence and boundary ([Definition](../boundary_criterion/README.md#definition)). A fourth was added later: **Self-image.** S carries an image of a whole in which S occurs. With it came the thesis: a part cannot hold a lossless image of the whole to which it belongs.

The study asks whether the thesis holds, what exactly it forbids, and whether clause 4 makes a formal difference between an information-based and a consciousness-based approach. It works in the framework of the [boundary criterion](../boundary_criterion/README.md): a finite irreducible Markov chain, parts as factors (simultaneous) or windows (alternating), an intervention as a start in a chosen state.

## Results in brief

An image that S carries of a target is a reading of S's states as distributions over the target; it is lossless if it determines the target, or, for a target in the future, if it is sufficient. As in clause 1, an image counts as an image for S only if it changes under intervention in the environment.

- Simultaneous parts never hold a lossless image of the present whole (Theorem 2.1, a counting argument and known). An image of the environment together with S's own earlier state is never lossless either: what S keeps of the world it must have forgotten about itself (2.2).
- A simultaneous part holds a sufficient image of the whole's future exactly when the kernel has constant rows on its fibers, a null set that makes the part deaf (3.1, 3.2). The loss of its predictive image is at least its inflow (3.3), so a simultaneous part that perceives never holds a lossless predictive image of the whole.
- For windows the thesis depends on the target of the image (2.4). At a visit, the present and the future are always held losslessly, even by open windows. The path since the last visit is lost exactly when the dynamics generates randomness, h(K) > 0; the world path read from the sequence of visits is lost exactly when F_A > 0.
- "The more a part is a 'who', the less world it can represent" holds as a bound on rates (5.1, 5.3), not on the image held; for the image held, only world image ≤ self-forgetting remains.
- Under the stationary distribution the self-share measures how well a part is predicted from itself, not how strongly it depends on itself: a thermometer gets a self-share near 1 (4.4). This led to an addendum in the [boundary-criterion note](../../../theory/identity/the-boundary-criterion.md#addendum-of-16-december-2026-what-the-self-share-measures).
- In the 88 classes of elementary cellular automata the self-image stays lossy, and the world image under intervention vanishes exactly for the sealed rules 0, 51 and 204. A hard trade-off between self-share and world image appears only under the uniform reference and for small blocks; with the marginals of π as reference there is no gap.
- The thesis itself is known, and almost everything else is known in substance, above all through Breuer (1995) and Wolpert (2008). What is new is mainly the distinction by kind of part and by target of the image. As long as both approaches use the same definitions, clause 4 makes no formal difference between them; one would arise only from a bridge rule that ties experience to a particular property of a self-image.

## Layout

| Path | Content |
| --- | --- |
| [`proofs/proofs.md`](proofs/proofs.md) | The theorems with full proofs and their status (proved, known, rewriting, recomputed, refuted, conjecture) |
| `proofs/checks/` | Exact checks of the theorems (`k1_zustand.py` … `k7_nachpruefung.py`; `lib.py` is an unchanged copy of the boundary-criterion tools, `lib4.py` extends it) and their outputs `out_*.txt` |
| [`automata/report.md`](automata/report.md) | Self-image, world image and self-share in all 88 classes of elementary cellular automata |
| `automata/` | The data of that report (CSV), its figure `pareto_fronten.png`, the figure of the note `tradeoff_by_reference.png`, the C and Python sources in `automata/code/`, and the residuals of the stationary distributions in `automata/profile/` |
| [`verification/theory.md`](verification/theory.md) | Independent verification of the theorems, with its own code in `verification/theory_code/` |
| [`verification/automata.md`](verification/automata.md) | Independent verification of the automata study, with its own code and data in `verification/automata_code/` and all cells with their outputs in `pruefung_klausel4_automaten.ipynb` |
| [`literature.md`](literature.md) | What is known, where, and what was not found |

The two verification reports were written before their findings were worked into the proofs, the report and the note; their findings are marked *[after verification, …]* in the proofs and in the report.

## Reproducing

Requirements: Python 3 with numpy, pandas, scipy, matplotlib and mpmath, and a C compiler (gcc).

- Theorems: in `proofs/checks/`, run `python3 k1_zustand.py` and likewise the other scripts; each prints what its `out_*.txt` records.
- Automata: compile the C programs in `automata/code/` as the header of each `.c` file says (for example `gcc -O3 -march=native -o selfimage selfimage.c -lm`). Then `pi_compute.py` writes the stationary distributions into `automata/pi_cache/`; for n = 12 it reads those of the boundary-criterion study from `../boundary_criterion/automata/pi_cache/`, which that study's pipeline regenerates. `sweep.py` and `sweep_ap.py` write the profiles into `automata/profile/`, `analysis.py` the summaries and fronts, `checks.py` the checks of Table 1, `knick_m.py`, `abteile_k4.py` and `abteile_eps.py` the tables on the kink and on the compartments, `figure.py` the figure of the report and `figure_tradeoff.py` the figure of the note.
- Verification: the scripts in `verification/theory_code/` and `verification/automata_code/`, as each report lists them. `abteile_mine.py` reads the wall words from the German original of the automata report, `automata/bericht.md`, which `automata/code/make_report.py` writes.

`figure.py` loads an optional plotting style from the Claude Science plugin when it is installed; without it, it prints "figure helpers not loaded" and draws the figure in matplotlib's default look. `figure_tradeoff.py` needs no such style. The column `pi_file` of `automata/profile/pi_residuals_n*.csv` and the notebook in `verification/automata_code/` record the absolute paths of the machine the study ran on.

The working language of the study was German. The Markdown texts in this folder are English translations of the German originals, checked number by number against them; script comments, file names and printed labels are German. `automata/code/make_report.py` produced the German original of the automata report.

## Not included

- The stationary distributions (`automata/pi_cache/`; in `verification/automata_code/` the folders `pi_mine/` and `pi_gth/` and the files `pi_mine_n*.csv`) and the profiles for each ring size (`automata/profile/profile_n*.csv`, `profile_ap_n*.csv`, `abteile_k4_k.csv`; `verification/automata_code/profile_mine_n*.csv`), about 95 MB together.
- The verifier's full recomputation of the summary and of the compartments for each horizon (`zusammenfassung_mine.csv`, `abteile_mine_k.csv`), and compiled binaries.

All of these are regenerated by the scripts.

## Provenance

Frank set the question and drafted the definition with Claude on 11 December 2026; the fourth clause was added after that. The proofs, computations and reports in this folder were produced by Claude agents on 15 and 16 December 2026 and checked by two further agents that had not seen the work being produced; their findings were worked in before the note was written.
