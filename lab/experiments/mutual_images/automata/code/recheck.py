"""recheck.py -- do the delivered programs reproduce the delivered data?

Compiles the five C programs anew from the sources in this folder into logs/scratch/build/ and recomputes
  * every profile part for n = 6..12 (k <= 24) and the parts for k <= 48 on 12 cells (wechsel),
  * the unconditional image for n = 6..12 (unbedingt),
  * the stationary distributions for n = 6..10 (pi_gth; larger rings with the argument "pi_all"),
  * the exact zero tests for n = 6..10 (exakt; larger rings with the argument "exakt_all"),
  * privacy without noise (privat),
and compares the output with the stored files, character by character (pi: byte by byte).
Writes recheck.csv: step, n, files, different.     usage: python3 recheck.py [pi_all] [exakt_all]
"""
import os
import subprocess
import sys
import time

import common as c

BUILD = os.path.join(c.SCRATCH, 'build')
ROWS = []


def run(prog, *args):
    r = subprocess.run([os.path.join(BUILD, prog), *[str(a) for a in args]], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)
    return r.stdout


def add(step, n, files, different, t0):
    ROWS.append(f'{step},{n},{files},{different}\n')
    print(step, 'n =', n, 'files', files, 'different', different, f'{time.time() - t0:.1f}s', flush=True)


if __name__ == '__main__':
    os.makedirs(BUILD, exist_ok=True)
    for prog, lib in (('pi_gth', ['-lm']), ('wechsel', ['-lm']), ('unbedingt', ['-lm']), ('exakt', []), ('privat', [])):
        subprocess.run(['gcc', '-O3', '-march=native', '-o', os.path.join(BUILD, prog), os.path.join(c.CODE, prog + '.c'), *lib],
                       check=True)
    t0 = time.time()
    for n in c.NS:
        mlist = ','.join(str(m) for m in c.MS if 2 * m <= n)
        files = bad = 0
        for rule in c.reps():
            for eps in c.EPS:
                new = run('wechsel', rule, n, repr(float(eps)), c.pi_file(rule, n, eps), c.K, mlist)
                with open(os.path.join(c.PARTS, f'n{n}_r{rule}_e{eps:.6g}.csv')) as fh:
                    old = ''.join(ln for ln in fh if not ln.startswith('R,'))
                files += 1
                bad += old != new
        add('profiles k <= 24 (wechsel)', n, files, bad, t0)
    files = bad = 0
    for rule in c.reps():
        for eps in c.EPS:
            new = run('wechsel', rule, 12, repr(float(eps)), c.pi_file(rule, 12, eps), 48, '2,3')
            with open(os.path.join(c.PROF, 'parts_k48', f'n12_r{rule}_e{eps:.6g}.csv')) as fh:
                old = fh.read()
            files += 1
            bad += old != new
    add('profiles k <= 48 (wechsel)', 12, files, bad, t0)
    for n in c.NS:        # unconditional image: one file per ring
        mlist = ','.join(str(m) for m in c.MS if 2 * m <= n)
        new = ['rule,n,eps,m,g,ref,k,U,F,HS\n']
        for rule in c.reps():
            for eps in c.EPS:
                out = run('unbedingt', rule, n, repr(float(eps)), c.pi_file(rule, n, eps), c.K, mlist)
                new += [ln[2:] + '\n' for ln in out.splitlines() if ln.startswith('U,')]
        with open(os.path.join(c.PROF, f'unbedingt_n{n}.csv')) as fh:
            add('unconditional image (unbedingt)', n, 1, int(fh.read() != ''.join(new)), t0)
    tmp = os.path.join(c.SCRATCH, 'pi_recheck.bin')
    for n in (c.NS if 'pi_all' in sys.argv else [n for n in c.NS if n <= 10]):
        files = bad = 0
        for rule in c.reps():
            for eps in c.EPS:
                run('pi_gth', rule, n, repr(float(eps)), tmp)
                with open(tmp, 'rb') as fa, open(c.pi_file(rule, n, eps), 'rb') as fb:
                    bad += fa.read() != fb.read()
                files += 1
        add('stationary distributions (pi_gth)', n, files, bad, t0)
    if os.path.exists(tmp):
        os.remove(tmp)
    for n in (c.NS if 'exakt_all' in sys.argv else [n for n in c.NS if n <= 10]):
        files = bad = 0
        for m in c.MS:
            if 2 * m > n:
                continue
            new = ''.join(run('exakt', rule, n, m, c.K) for rule in c.reps())
            with open(os.path.join(c.PROF, 'parts_exakt', f'exakt_n{n}_m{m}.csv')) as fh:
                bad += fh.read() != new
            files += 1
        add('exact zero tests (exakt)', n, files, bad, t0)
    new = ['rule,n,m,g,groups,private_groups,rests,private_rests,rounds,classes,max_first,mean_first\n']
    for n in c.NS:
        for m in c.MS:
            if 2 * m <= n:
                new += [run('privat', rule, n, m) for rule in c.reps()]
    with open(os.path.join(c.OUT, 'privat_ohne_rauschen.csv')) as fh:
        add('privacy without noise (privat)', 'all', 1, int(fh.read() != ''.join(new)), t0)
    for prog in ('pi_gth', 'wechsel', 'unbedingt', 'exakt', 'privat'):
        os.remove(os.path.join(BUILD, prog))
    os.rmdir(BUILD)
    with open(os.path.join(c.OUT, 'recheck.csv'), 'w') as fh:
        fh.write('step,n,files,different\n')
        fh.writelines(ROWS)
    print('recheck done:', sum(int(r.rstrip().split(',')[-1]) for r in ROWS), 'differences')
