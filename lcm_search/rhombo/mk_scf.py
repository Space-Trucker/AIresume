#!/usr/bin/env python3
"""HSE06 single point at a relaxed geometry with a denser k grid (same cell, nq, cutoffs).
usage: mk_scf.py template.in relax.out block k out.in prefix
  block = which 'ATOMIC_POSITIONS (crystal)' block of relax.out to use, counted from the end (1 = last)."""
import sys, re
tin, tout, blk, k, out, prefix = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], sys.argv[6]
s = open(tin).read(); t = open(tout).read()
s = re.sub(r"calculation = '[^']*'", "calculation = 'scf'", s); s = re.sub(r"prefix = '[^']*'", f"prefix = '{prefix}'", s)
s = re.sub(r'&IONS\n/\n', '', s); s = s.replace('tstress = .true.', 'tstress = .false.')
s = re.sub(r'K_POINTS automatic\n.*', f'K_POINTS automatic\n{k} {k} {k} 0 0 0', s)
idx = [m.start() for m in re.finditer(r'ATOMIC_POSITIONS \(crystal\)', t)]
rows = [l.split()[:4] for l in t[idx[-blk]:].split('\n')[1:11]]
L = s.split('\n'); a = L.index('ATOMIC_POSITIONS crystal')
L[a + 1:a + 11] = [' '.join(r) for r in rows]
open(out, 'w').write('\n'.join(L)); print(out, 'positions from block', len(idx) - blk + 1, 'of', len(idx))
