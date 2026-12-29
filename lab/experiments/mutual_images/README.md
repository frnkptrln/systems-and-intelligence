# Information for S: mutual images

**Status:** Bounded working study with proofs and exact computations, 23–24 December 2026, independently verified with the exceptions named under [Checks](#checks). Not a repository claim.
**Note:** [Mutual Images: When Two Parts Hold Each Other Without Loss](../../../theory/identity/mutual-images.md) states the results and what they mean. This folder holds the proofs, a part of them also in Lean, the cellular-automata study, both verification reports, the literature check, and the code and data behind them.

## The question

The study continues the [boundary criterion](../boundary_criterion/README.md) and [clause 4, the self-image](../self_image/README.md). The draft definition of 11 December 2026 had the consequence that access to another perspective runs only through differences that cross the boundary ("I would have to listen to you", [Definition](../boundary_criterion/README.md#definition)); the note on clause 4 left open whether two open parts can represent each other losslessly.

It asks when one part can hold the state of another without loss, when two parts can hold each other, what that costs, what of the other stays private, and what this means for the thesis that individual minds are perspectives of a single consciousness. The framework is the one of the two earlier studies: a finite irreducible Markov chain, parts as factors (simultaneous) or windows (alternating), an intervention as a start in a chosen state.

## Results in brief

Part 1 holds part 2 at offset k, or carries a lossless image of it, if the state of part 1 at time t + k determines the state of part 2 at time t. The round trip of two parts that hold each other is the sum of their offsets.

- One simultaneous part can hold another at an offset k ≥ 1 even if the world generates randomness; it is then open, unless the other is its own coarsening (Theorem 2.1). If every state can be reached from every state in one step, no image at an offset k ≠ 0 is lossless (2.1(e)).
- Two simultaneous parts hold each other with a nonzero round trip only as renamed copies, shifted in time, that read one clock, never in an aperiodic world (2.3). Between free parts with q states each, a positive round trip takes at least q steps, whatever the rest of the world does (2.6). If N parts with q states each make up the world and all hold each other, every positive round trip takes at least q^(N−1) steps; for N ≥ 3 and every q there are worlds that attain this, except for three bits (7.3, 7.5). Which round trips occur in such worlds is settled (2.8, 7.6).
- Two windows can hold each other's last visit in an aperiodic world that generates randomness; their exit states then run on one deterministic cycle (6.2). If two windows that cover the world hold each other's whole last sojourn, the world is a deterministic cycle (6.3).
- A part that holds another of equal size keeps of its own earlier state only what the other shared with it at that time (2.2). Of the two measures for a lossy image, rest held fixed or averaged out, neither obeys all flow bounds, and the direct flow bounds neither (4.2). Under every product reference, every image loses at least the private share (5.3). Two parts are independent if their sealed hulls are free and move independently (8.1).
- In the 88 classes of elementary cellular automata with noise on every cell, no image is lossless. Adjacent blocks carry lossy images of each other in both directions whenever the rule depends on both neighbors; with a gap between the blocks this becomes rarer. Against the flow of the one-sided rules the image is exactly zero until the ring closes, and in the additive rules 60, 90, 105 and 150 an image can be encrypted by the rest.
- The larger part is known or known in its core. Of the 31 statements that the literature check and its supplement cover, 1 is known, 16 are known in their core and 14 were not found in this form, which says nothing about priority. The theorems neither support nor refute the thesis about consciousness.

## Layout

| Path | Content |
| --- | --- |
| [`proofs/proofs.md`](proofs/proofs.md) | The 27 theorems and four lemmas with full proofs and their status (proved, known, rewriting, recomputed, refuted, open) |
| `proofs/checks/` | Exact checks of the theorems (`m1_state_images.py` … `m8_round_trips.py`, the search `m7b_search_witnesses.py`; `mk.py` is an unchanged copy of the tools of the self-image verification, `wb.py` extends it) and their outputs `out_*.txt` |
| [`automata/report.md`](automata/report.md) | Two blocks on a ring in all 88 classes of elementary cellular automata |
| `automata/` | The small result tables of that report (`tabellen/` and the CSV files beside it) and the C and Python sources in `automata/code/` |
| [`verification/theory.md`](verification/theory.md) | Independent verification of the theorems, with its own code in `verification/theory_code/` |
| [`verification/automata.md`](verification/automata.md) | Independent verification of the automata study, with its own code and data in `verification/automata_code/` |
| [`literature.md`](literature.md) | What is known, where, and what was not found |
| [`lean/`](lean/README.md) | Most of the theorems that depend only on which transitions are possible, stated and proved in Lean 4, with each statement beside the sentence of the note that it stands for and a list of what is left out |

The two verification reports and the literature check were written before their findings were worked into the proofs, the report and the note; the findings are marked *[after verification, …]* and *Literature:* in the proofs and *[after verification, finding …]* in the report. Section 7 of the theory verification is the later check of the corrected proofs.

## Reproducing

Requirements: Python 3 with numpy and pandas, and a C compiler (gcc). The proof scripts and the verification of the theorems need only the standard library. The times are those of one process at a time on a cloud machine with two shared cores.

- **Theorems** (about 7 minutes): in `proofs/checks/`, run `python3 m1_state_images.py` and likewise the other scripts; each rewrites its `out_*.txt`. m1 takes about 4 minutes, m3 and m4 about 1 minute each, the others less.
- **Automata** (30 to 45 minutes from nothing): `sh automata/code/run_all.sh` compiles the C programs and writes every table and the report. It skips parts that are already there, so it can be started again after an interruption. It reads three tables of the earlier studies: `klassen_88.csv` and `prove_m6_T8_reps.csv` in `../boundary_criterion/automata/` and `zusammenfassung.csv` in `../self_image/automata/`.
- **Verification of the theorems** (about 2 minutes): the scripts in `verification/theory_code/`; each prints what its `out_*.txt` records.
- **Lean proofs** (1 to 2 minutes): in `lean/`, run `lake build` and `lake env lean -j2 AxiomCheck.lean`. This needs Lean 4.33.0 and nothing else.
- **Verification of the automata study** (about 30 minutes): in `verification/automata_code/`, compile the four `.c` files (for example `gcc -O3 -march=native -o pruef pruef.c -lm`), run `bash lauf.sh`, `./einfach 12 2 EPS 24 out/e_12_2_EPS.bin` for EPS = 0.001, 0.01 and 0.1, and `./nullen14 out/nullen14.csv`. The Python scripts evaluate these files; `vergleich.py` also needs the profiles that `run_all.sh` writes.

Before this folder was committed, the proof scripts, the whole automata pipeline, the scripts of the theory verification and the evaluation scripts of the automata verification were run again from its files. Outputs and tables came out identical, except for the run times that some of them record. `lauf.sh` was not repeated in full: one of its profiles, one `einfach` file and `nullen14.csv` were computed again, also with identical results.

A quick check of seven numbers of the note takes less than a minute:

```bash
cd lab/experiments/mutual_images/automata/code && sh build.sh
./pi_gth 170 6 0.001 /tmp/pi_a.bin && ./wechsel 170 6 0.001 /tmp/pi_a.bin 24 2 | grep '^K,170,6,0.001,2,1,u,3,'
./wechsel 90 12 0.01 - 24 2 | grep '^K,90,12,0.01,2,0,u,2,'
./pi_gth 23 12 0.01 /tmp/pi_b.bin && ./wechsel 23 12 0.01 /tmp/pi_b.bin 24 2 | grep '^S,23,12,0.01,2,1,'
cd ../../proofs/checks && python3 m7_after_verification.py | grep -E '0\.0229198|0\.988592|h\(K\) = 0\.4,'
```

The K lines end with Rec, Self, F, G, FR, DF, DG for a block of 2 bits: F = 1.941 in the first is 0.971 of the block, G = 1.617 in the second 0.809. The S line ends with I(B1; B2) = 0.643 bit, the same given the rest, 0.0023 bit, and two correlations with the environment. The last command prints 0.0229198 bit, e = 0.988592 and h(K) = 0.4 bit.

### Where the numbers of the note come from

| Number | File | Program |
| --- | --- | --- |
| h(K) = 1/3 bit in a world whose parts hold each other (2.3) | `proofs/checks/out_m1_state_images.txt`, part D | `m1_state_images.py` |
| h(K) = 0.4 bit for the two windows (6.2) | `proofs/checks/out_m4_windows.txt`, `out_m7_after_verification.txt` | `m4_windows.py`, `m7_after_verification.py` |
| e = 0.988592 (4.3), 0.0229198 bit (8.1(d)), 15 of the 35 sets of positions for five bits (7.4) | `proofs/checks/out_m7_after_verification.txt` | `m7_after_verification.py` |
| 78 classes, at least 0.229 bit per direction (smallest value 0.2298) | `automata/tabellen/t02_benachbart.csv` | `tables.py` |
| numbers of classes with a mutual image | `automata/tabellen/t03_klassenzahlen.csv`, `t03b_durch_die_luecke.csv` | `tables.py` |
| 0.971 and 0.684 of the block | `automata/tabellen/t05_am_naechsten.csv`; the later state alone: `t05c_am_naechsten_unbedingt.csv` | `tables.py` |
| 0.809 of the block | `automata/tabellen/t04_klassen_n12_m2.csv`, rule 90, `mutG_d0` divided by 2 bit | `tables.py` |
| one-way images | `automata/tabellen/t06_einseitig.csv`, `t06b_mit_dem_fluss.csv` | `tables.py` |
| 0.643, 0.11, 0.0023, 0.751 and 0.460 bit | `automata/tabellen/t07_zweiphasen.csv` | `tables.py` |
| about 1 bit for the classes 23, 77, 178 and 232 under another product reference (F = 0.967, G = 1.022 bit after 3 steps) | printed, less than 1 second | `other_reference.py` |
| 78 of 280 cases, 2.709 bit | `automata/tabellen/t08_verschluesselt.csv`, `t08a_groesstes_G.csv` | `tables.py` |
| 244 encrypted cases, all covered by the lemma | [`automata/report.md`](automata/report.md), section 3.5; recomputed in `verification/automata_code/out/lemma.txt` | `make_report.py`; `lemma.py` |
| privacy without noise: 15 classes, 23 of 24, 12.6% | `automata/tabellen/t09a_privat_zahlen.csv` | `tables.py` |
| rule 7: 0.910, 0.661 and 0.588 bit | `automata/tabellen/t10b_zielkonflikt_n12_m3.csv` | `tables.py` |

The numbers of the proofs stand at each theorem in the line *Recomputed*, which names the script; the numbers of the report stand above a line *Source* that names the table and the script.

The working language of the study was German. The two verification reports and the literature check are English translations of the German originals, checked number by number against them; the proofs and the automata report were written in English. File names, some script comments and some printed labels are German. For this folder, pointers and paths in the texts and scripts were adapted, and the model name that the originals give for the verifiers was left out. In the automata report the measure for class 12 is now named, at two places (summary item 5 and row 14 of section 4). After the reading of the English page, the references of the bound for the classes 23, 77, 178 and 232 were named in the report (summary item 6 and row 16 of section 4), and 0.230 bit became 0.2298 bit (summary item 3); seven sentences of the proofs were corrected (row 2.3 of the table in section 0; 2.3(a); 5.4(e); section 10, points 1 and 5 and the second point of "What does not follow"; section 11, point 10), and details of two sources in the proofs and in the literature check. The corrected sentences are marked, except in the table and in the source list of the proofs.

## Not included

- The stationary distributions (`automata/pi_cache/`), the profiles for each ring (`automata/profile/`), the logs, and four large tables: `automata/zusammenfassung.csv` (29 MB), `anordnungen.csv` (19 MB), `unbedingt_anordnungen.csv` and `exakt_nullen.csv`. In the report, files that are not here are marked †.
- The verifier's binary profiles (`verification/automata_code/out/*.bin`), its zero test for every case (`nullen.csv`, 2.4 MB), and compiled programs.
- The German note, the report of a third reader who compared that note line by line with this material, the report of the reader of the English page, and the reports and programs of the later readers of Theorems 2.8, 7.5 and 7.6 and of the Lean statements.

Except for the last item, all of these are regenerated by the programs.

## Checks

The proofs and the automata study were each checked by an agent that had no part in the work, with its own code; the findings are in the two reports and have been worked in. The theory verifier has re-read every passage of the proofs that was changed after its first report. Eight places corrected after that, and the corrections of the automata report, were read by the agent that read the English page. The third reader compared the German note with the proofs, the report, both verifications and the literature check and found 26 points: one false statement, six overdrawn ones, eleven imprecise ones and eight of language; they are corrected. A further agent read the English page against all of this and recomputed the numbers of its automata section and its small examples with its own code; its findings are worked in. It then read the corrections.

Theorems 2.8, 7.5 and 7.6, with the script `m8_round_trips.py` and the sentences that refer to them, were added later on 24 December, after all these readings. A reader who had no part in writing them followed the proofs line by line and tested the theorems with separate programs. No gap was found; missing hypotheses in sentences beside the theorems were added. The author of the literature supplement had reached 7.5 independently and read its proof as well, with the same result.

Of all verdicts on the literature, only three (2.3, 6.2, 7.2) were compared with it a second time; for 6.2 the cited source could not be opened. Nobody has checked the derivations that the literature supplement marks as its own or, with separate code, the counts over random families in the proofs and the walls. The two verifiers and the readers of the German note and of the English page are agents of one and the same model, and the later readers are agents too, so shared blind spots are not excluded. As of 24 December 2026 no human has read Theorems 2.8, 7.5 and 7.6 or the Lean statements; the reports mention no check of the rest by a human.

Most of the theorems that depend only on which transitions are possible were proved a second time in Lean, whose kernel checks the proofs ([`lean/`](lean/README.md) lists the rest). The statements held. The note lacked one hypothesis that the proofs name, that windows are nonempty; it has been added. Lean does not check that its statements say what the note says. A reader who had no part in writing them read all 33 against the note and the proofs and found none that says something else.

## Provenance

Frank set the question. The proofs, code and data of a first version of 16 December 2026 were lost with the session that produced them; only the question, the text on the automata, a table of the literature status and a list of sources survived. The proofs, computations and reports in this folder were produced anew by Claude agents on 23 and 24 December 2026; who has read or checked which part is said under [Checks](#checks).
