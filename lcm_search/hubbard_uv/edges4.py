#!/usr/bin/env python3
"""Print 'VBM_up VBM_dn CBM_up CBM_dn' (eV) of a pw.x output, using ../analyze.py (for band_character.py)."""
import sys
sys.path.insert(0, "/home/user/AIresume/lcm_search")
import analyze
data, *_ = analyze.parse(sys.argv[1])
r = analyze.edges(data)
print(f"{r['up'][0]:.3f} {r['dn'][0]:.3f} {r['up'][1]:.3f} {r['dn'][1]:.3f}")
