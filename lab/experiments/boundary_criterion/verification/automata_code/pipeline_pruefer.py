"""Pruefer: Aufrufe der C-Programme in der benutzten Reihenfolge (zur Wiederholung).
Alles in diesem Ordner (verification/automata_code/). Je ein Prozess, OMP_NUM_THREADS=1.

  gcc -O3 -march=native -o refute_bs refute_bs.c
  gcc -O3 -march=native -o wallprove wallprove.c
  gcc -O3 -march=native -o r37_ringcycles r37_ringcycles.c
  gcc -O3 -march=native -o r73_compartment r73_compartment.c -lm

Teil 1a  Beweis der 39 kuerzesten Wandwoerter:   wallprove RULE WORT SPALTE 7 3000      -> walls_proof_39.csv
         Minimalitaet (Laenge m_min-1):          refute_bs RULE L R 11 - minimal/...     -> minimality_refutation.csv
         Vollstaendigkeit bei m_min:             refute_bs RULE m R 21 - canon/... ; wallprove auf den Rest
                                                                                          -> completeness_mmin.csv, canonical_walls.json
Teil 1b  48 wandlose Klassen, Laenge 12:         refute_bs RULE 12 r 5 - nowall/...      -> nowall_L12_refutation.csv
Teil 1c  K1/K2: F^(q+p)=F^q, q+p<=10            (numpy, alle Woerter der Laenge 21)      -> k1k2_check.csv
Teil 2   Regel 37, L=9..14: refute_bs 37 L R 1 - r37/open_L{L}_R.txt ; refute_bs 37 L W 1 r37/open_L{L}_R.txt r37/open_L{L}_W.txt
         Regel 37, L=16,20: refute_bs 37 L r 2 - ... ; refute_bs 37 L W 1 ...           -> r37/log_*.txt, r37/*.witness(.gz), *.tpl
         Ringzyklen:        r37_ringcycles 37 3 22 4                                     -> out_r37_ringcycles_3_22.txt
         Front-Beweis:      python3 r37_front_beweis.py
         Zusatz:            python3 r37_zusatz.py                                         -> r37_zeugen_kompakt.json
Teil 3   r73_compartment 73 1 20 0 0                                                      -> rule73_compartment_cycles_pruefer.csv
         abteile_pruefer.run_rule(...) Saaten 9001..9008                                  -> abteile_pruefer_summary.csv, abteile_pruefer_73_108_33.json
Teil 4   rauschen_pruefer.stationary / block_info                                         -> rauschen_n10_eps001_vergleich.csv,
                                                                                             rauschen_eps_gitter_k4.csv, rauschen_88_n10_k4.csv
Zeugenpruefung: Stichproben jeder Zeugen-Datei mit numpy nachsimuliert (unabhaengiger Codepfad), 0 Abweichungen.
"""
