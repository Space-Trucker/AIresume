"""Band edges and spin windows from a collinear pw.x output (verbosity='high').

Definitions follow the compensated-magnet ledger:
  win_VB = VBM(edge spin) - VBM(other spin);  win_CB = CBM(other spin) - CBM(edge spin)
  a state is occupied if its occupation is above 0.5.
"""
import re, sys

def parse(path):
    txt = open(path).read()
    last = txt.rfind("End of self-consistent calculation")
    if last < 0:
        last = txt.rfind("End of band structure calculation")
    tail = txt[last:]
    out = {}
    for spin, label in (("up", "SPIN UP"), ("dn", "SPIN DOWN")):
        i = tail.find(label)
        j = tail.find("SPIN DOWN") if spin == "up" else tail.find("the Fermi energy")
        if j < 0:
            j = tail.find("highest occupied")
        block = tail[i:j]
        eigs, occs = [], []
        for kb in re.split(r"\n\s+k =", block)[1:]:
            e_part, _, o_part = kb.partition("occupation numbers")
            e = [float(v) for v in re.findall(r"-?\d+\.\d+", e_part.split("\n", 1)[1])]
            o = [float(v) for v in re.findall(r"-?\d+\.\d+", o_part)][: len(e)]
            eigs.append(e); occs.append(o)
        out[spin] = (eigs, occs)
    m = re.findall(r"total magnetization\s+=\s+(-?\d+\.\d+)", txt)
    a = re.findall(r"absolute magnetization\s+=\s+(-?\d+\.\d+)", txt)
    E = re.findall(r"!\s+total energy\s+=\s+(-?\d+\.\d+)", txt)
    return out, (float(m[-1]) if m else None), (float(a[-1]) if a else None), (float(E[-1]) if E else None)

def edges(data):
    res = {}
    for s, (eigs, occs) in data.items():
        occ = [e for ek, ok in zip(eigs, occs) for e, o in zip(ek, ok) if o > 0.5]
        emp = [e for ek, ok in zip(eigs, occs) for e, o in zip(ek, ok) if o <= 0.5]
        res[s] = (max(occ), min(emp))
    return res

if __name__ == "__main__":
    for p in sys.argv[1:]:
        data, m, am, E = parse(p)
        r = edges(data)
        vbm_s = max(r, key=lambda s: r[s][0]); cbm_s = min(r, key=lambda s: r[s][1])
        oth = {"up": "dn", "dn": "up"}
        gap = r[cbm_s][1] - r[vbm_s][0]
        winV = r[vbm_s][0] - r[oth[vbm_s]][0]
        winC = r[oth[cbm_s]][1] - r[cbm_s][1]
        print(f"{p}\n  E = {E} Ry  total mag = {m}  abs mag = {am}")
        for s in r:
            print(f"  {s}: VBM {r[s][0]:.3f}  CBM {r[s][1]:.3f}  spin gap {r[s][1]-r[s][0]:.3f} eV")
        print(f"  gap {gap:.3f} eV | VBM spin {vbm_s}, CBM spin {cbm_s} -> {'UNIPOLAR' if vbm_s==cbm_s else 'BIPOLAR'} | hole window {winV:.3f} eV, electron window {winC:.3f} eV")
