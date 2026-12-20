# Information for S: the boundary criterion

**Status:** Bounded working study with proofs and exact computations, 14–15 December 2026, independently verified. Not a repository claim.
**Note:** [The Boundary Criterion: When One Dynamics Splits into Sealed Perspectives](../../../theory/identity/the-boundary-criterion.md) states the results and what they mean. This folder holds the proofs, the cellular-automata study, both verification reports, the literature check, and the code and data behind them.

## Definition

Draft of 11 December 2026 (Frank, with Claude). Given a dynamics and in it a part S with environment E:

1. **Effect.** A difference in E is information for S if it changes S's future under intervention, not merely as a correlation. The alternatives are thus fixed by the dynamics itself, not by an outside observer.
2. **Self-dependence.** S counts as a "who" only if S's future depends mainly on S's own state. Otherwise every thermometer would be a subject.
3. **Boundary.** Two world states that make no difference to S's future collapse for S. S's perspective is the resulting partition of the world.

Consequences sketched at the time: forgetting becomes formal (a perspective is a lossy map); in reversible dynamics the whole loses nothing, and loss exists only for parts; the whole has no environment and therefore no perspective; access to another perspective runs only through differences that cross the boundary ("I would have to listen to you").

Left open then: the threshold in clause 2 ("self-dependence comes in degrees, and where the cut lies is the boundary criterion"), measurable in cellular automata; experience, which would need a postulate of its own; novelty. Added later: a fourth clause, Self-image (S carries an image of a whole in which S occurs), with the claim "a part cannot hold a lossless image of the whole to which it belongs". Clause 4 is treated in [`../self_image/`](../self_image/README.md).

The question of the boundary criterion, as posed on 11 December: when does a single dynamics split into many mutually sealed perspectives?

## Results in brief

The setting is a finite irreducible Markov chain; an intervention is a start in a chosen state; a part is either a factor (a function of the simultaneous state) or a window (a subset of states, seen through Hoffman's trace chain).

- Sealing has an exact dynamic characterization for each kind of part: a factor is sealed iff the chain is strongly lumpable with respect to it; a window is sealed iff it has a single door, one entry distribution for every way in; two simultaneous parts are both sealed iff they are no-signaling, and from three parts on no-signaling requires every union of parts to be sealed.
- Sealed parts are deaf: they receive no information about the rest. In deterministic dynamics a sealed factor enters a loop after at most |Σ| steps.
- Sealed windows run independently under a fixed start; under the stationary distribution only as a mixture.
- In the finite setting the dynamics singles out no threshold for the self-share: sealing is a null set for nontrivial parts, the graded measures are continuous where they are defined (with the stated exceptions), and a maximum criterion is a rule that has to be stipulated.
- In elementary cellular automata sealing comes from Kůrka's blocking words, here called walls: 39 of 88 classes have them, the compartments between walls are deaf, and rich inner dynamics occur only in rule 73.
- The literature check did not find two smaller pieces: the forgetting identity in explicit form with its equality case, and the gap between observation and intervention for windows. The rest is known in substance.

## Layout

| Path | Content |
| --- | --- |
| [`proofs/proofs.md`](proofs/proofs.md) | The theorems with full proofs and their status (proved, known, recomputed, refuted, corrected, conjecture) |
| `proofs/checks/` | Exact checks of the theorems (`s1_faktor.py` … `s7_stetigkeit.py`, `opt_spurordnung.py`, shared code in `lib.py`) and their outputs `out_*.txt`; `s7_diagramm.py` writes the self-share curve of Theorem 9 |
| [`automata/report.md`](automata/report.md) | Walls, compartments and noise in all 88 classes of elementary cellular automata |
| `automata/` | The data of that report (CSV and text files), the C and Python sources in `automata/code/`, and the wall tables in `automata/walltables/` |
| [`verification/theory.md`](verification/theory.md) | Independent verification of the theorems and the note, with its own code in `verification/theory_code/` (written without importing `lib.py`) |
| [`verification/automata.md`](verification/automata.md) | Independent verification of the automata study, with its own code and data in `verification/automata_code/` |
| [`literature.md`](literature.md) | What is known, where, and what was not found |

The two verification reports were written before their findings were worked into the proofs, the report and the note; their findings are marked *[after verification]* in the proofs and collected in the correction box at the top of the automata report.

## Reproducing

Requirements: Python 3 with numpy, pandas and mpmath, and a C compiler (gcc).

- Theorems: in `proofs/checks/`, run `python3 s1_faktor.py` and likewise the other scripts; each prints what its `out_*.txt` records. `python3 s7_diagramm.py` writes `eigenanteil_kopplung.csv` (41 values) into the current directory and checks seven of them against the proofs.
- Automata: compile the C programs as the header of `automata/code/pipeline.py` says, then run `python3 automata/code/pipeline.py <step>`. By that header a full rerun takes about 30 minutes on one core. The stationary distributions are cached in `automata/pi_cache/`, which is not in the repository; `automata/code/noise_info.py` creates it on the first run.
- Verification: the scripts `c1_*.py` to `c9_*.py` in `verification/theory_code/`, and the calls listed in the header of `verification/automata_code/pipeline_pruefer.py`.

The working language of the study was German. The Markdown texts in this folder are English translations of the German originals, checked number by number against them; script comments, file names and printed labels are German. `automata/code/make_report.py` produced the German original of the automata report and does not produce `report.md`.

## Not included

- The witness files of the rule-37 check (about 160 MB); the scripts in `verification/automata_code/` regenerate them.
- The cache `automata/pi_cache/`, compiled binaries, and one compressed candidate list of the rule-37 check (`r37/open_L20_r2.txt.gz`, regenerable).
- The full text of Schüle and Stoop (2012), which the verifier read; it is cited, not copied.

## Provenance

Frank set the question and drafted the definition with Claude on 11 December 2026. The proofs, computations and reports were produced by Claude agents on 14 and 15 December 2026 and checked by two further agents that had not seen the work being produced; their findings were worked in before the note was written.
