"""Pruefer, Regel 37: computergestuetzter Beweis, dass kein homogenes Wort 0^n oder 1^n (beliebiges n,
beliebige Spalte) eine Wand ist.

Konfiguration z auf Z: links halbunendlich die Wanderwelle W21 (raeumlich 21-periodisch), rechts 0^inf.
Geprueft wird (exakt, im Lichtkegel, ohne Ring und ohne Annahme ueber Zellen ausserhalb):
  (1) Die reine Welle erfuellt auf dem 21er-Ring F^8(w) = Verschiebung um 1 nach rechts.
  (2) F^8(z^400) = Verschiebung um 1 nach rechts von z^400 auf dem ganzen Fenster
      [b0 - 408 - 42, Front + 60), das den Lichtkegel der Grenze vollstaendig enthaelt.
  (3) Rechts des Fensters: homogen 0 (t und t+8 gerade); links des Fensters: reine Welle.
Daraus folgt F^(400+8k)(z) = sigma^k(F^400(z)) fuer alle k >= 0: Die Front (rechteste Zelle, die von der
homogenen Bahn abweicht) rueckt alle 8 Schritte genau eine Zelle vor, fuer immer. Jede Zelle des
Nullbereichs weicht also irgendwann von der Bahn der Nullkonfiguration ab. Damit ist (0^n, p) fuer
jedes n und p keine Wand (Zeugenpaar: z mit dem Wort im Nullbereich, und 0^inf). Fuer 1^n nimmt man
F(z) und F(0^inf) = 1^inf.
"""
import numpy as np

tab = np.array([(37 >> i) & 1 for i in range(8)], dtype=np.uint8)
def step_open(seg):  # endliches Segment, Lichtkegel schrumpft je Seite um eine Zelle
    return tab[4 * seg[:-2] + 2 * seg[1:-1] + seg[2:]]
def Fring(x):
    return tab[4 * np.roll(x, 1) + 2 * x + np.roll(x, -1)]

W = '###.#.#.....#...####.'
w = np.array([1 if c == '#' else 0 for c in W], dtype=np.uint8)

# (1)
y = w.copy()
for _ in range(8): y = Fring(y)
ok1 = np.array_equal(y, np.roll(w, 1))

# (2) exakte Lichtkegelrechnung
Lw, Rz = 1600, 1600
seg0 = np.concatenate([np.concatenate([w] * (Lw // 21 + 1))[-Lw:], np.zeros(Rz, dtype=np.uint8)])
b0 = Lw
X = {0: seg0}; cur = seg0
for t in range(1, 409):
    cur = step_open(cur); X[t] = cur
def window(t, a, c):  # absolute Zellindizes [a,c) zur Zeit t
    return X[t][a - t:c - t]
t, q, D = 400, 8, 1
a = b0 - (t + q) - 42
xt = window(t, b0 - 300, b0 + 300); dev = np.nonzero(xt != (t % 2))[0]; front = b0 - 300 + dev.max()
c = front + 60
ok2 = np.array_equal(window(t + q, a + D, c + D), window(t, a, c))
# (3)
ok3r = np.all(window(t, c, b0 + Rz - (t + q) - 1) == 0) and np.all(window(t + q, c + D, b0 + Rz - (t + q) - 1) == 0)
ph = [s for s in range(21) if all(seg0[j] == w[(j + s) % 21] for j in range(Lw))][0]
pw = np.array([w[(j + ph) % 21] for j in range(4200)], dtype=np.uint8)
for _ in range(t): pw = Fring(pw)
ok3l = np.array_equal(window(t, t, a), pw[t:a])
pw2 = pw.copy()
for _ in range(q): pw2 = Fring(pw2)
ok3l2 = np.array_equal(window(t + q, t + q, a + D), pw2[t + q:a + D])

print('(1) reine Welle: F^8 = Verschiebung um 1 nach rechts:', ok1)
print('(2) F^8(z^400) = Verschiebung von z^400 auf Fenster [%d,%d), Laenge %d, Front %d Zellen tief:' % (a, c, c - a, front - b0), ok2)
print('(3) rechts homogen:', ok3r, ' links reine Welle (t, t+8):', ok3l, ok3l2)
print('=> Frontgeschwindigkeit 1/8 Zelle je Schritt fuer alle Zeiten:', ok1 and ok2 and ok3r and ok3l and ok3l2)
