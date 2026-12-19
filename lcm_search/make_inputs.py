"""Generate pw.x inputs for ordered Fm-3m Sr2CrBO6 (B = Os, Ru), 10-atom fcc primitive cell."""
import sys, pathlib
PSEUDO = "./pp"  # symlink to pslibrary 1.0.0 PAW sets generated with ld1.x (QE 7.4.1): pp/pbe and pp/rel-pbe
BOHR = 0.529177210903

def pw_input(B, calc, mag, a_ang=7.82, x=0.248, ecut=60, k=8, U=(3.0, 1.5), soc=False, nbnd=None, prefix=None, kpath=None, extra="", hyb=0, nq=2, ecutfock=120, nc=0):
    prefix = prefix or f"{B}_{mag}"
    fct = "rel-pbe" if soc else "pbe"
    sB = 0.4 if mag == "FM" else 0.4
    sCr = 0.6 if mag == "FM" else -0.6
    sys_extra = ""
    if soc:
        sys_extra = "  noncolin = .true.\n  lspinorb = .true.\n" \
            f"  angle1(1) = {0 if mag=='FM' else 180}\n  angle1(2) = 0\n  angle2(1) = 0\n  angle2(2) = 0\n"
        spin = "  starting_magnetization(1) = 0.6\n  starting_magnetization(2) = 0.4\n"
    else:
        sys_extra = "  nspin = 2\n"
        spin = f"  starting_magnetization(1) = {sCr}\n  starting_magnetization(2) = {sB}\n"
    if hyb:
        sys_extra += f"  input_dft = 'hse'\n  nqx1 = {nq}\n  nqx2 = {nq}\n  nqx3 = {nq}\n  ecutfock = {ecutfock}\n  exxdiv_treatment = 'gygi-baldereschi'\n  x_gamma_extrapolation = .true.\n"
    if nbnd:
        sys_extra += f"  nbnd = {nbnd}\n"
    atoms = [("Cr", 0, 0, 0), (B, .5, .5, .5), ("Sr", .25, .25, .25), ("Sr", .75, .75, .75)]
    for s in (1, -1):
        atoms += [("O", s * x, 0, 0), ("O", 0, s * x, 0), ("O", 0, 0, s * x)]
    pos = "\n".join(f"{e:3s} {p:12.8f} {q:12.8f} {r:12.8f}" + ("   0 0 0" if e in ("Cr", B, "Sr") else ("   1 0 0" if p else ("   0 1 0" if q else "   0 0 1"))) for e, p, q, r in atoms)
    ions = "&IONS\n/\n" if calc in ("relax", "vc-relax") else ""
    cell = "&CELL\n  cell_dofree = 'ibrav'\n  press_conv_thr = 0.2\n/\n" if calc == "vc-relax" else ""
    kblock = f"K_POINTS automatic\n{k} {k} {k} 0 0 0\n" if kpath is None else kpath
    hub = "" if hyb else f"HUBBARD (ortho-atomic)\nU Cr-3d {U[0]}\nU {B}-{'5d' if B=='Os' else '4d'} {U[1]}\n"
    if nc:  # PseudoDojo v0.4 scalar-relativistic ONCVPSP inputs, regenerated as UPF with oncvpsp.x
        species = f"ATOMIC_SPECIES\nCr 51.996 Cr-sp.upf\n{B} {190.23 if B=='Os' else 101.07} {B}-sp.upf\nSr 87.62 Sr-sp.upf\nO  15.999 O.upf\n"
    else:
        species = f"ATOMIC_SPECIES\nCr 51.996 Cr.{fct}-spn-kjpaw_psl.1.0.0.UPF\n{B} {190.23 if B=='Os' else 101.07} {B}.{fct}-spn-kjpaw_psl.1.0.0.UPF\nSr 87.62 Sr.{fct}-spn-kjpaw_psl.0.2.3.UPF\nO  15.999 O.{fct}-n-kjpaw_psl.0.1.UPF\n"
    occ = "  occupations = 'smearing'\n  smearing = 'gaussian'\n  degauss = 0.005\n"
    return f"""&CONTROL
  calculation = '{calc}'
  prefix = '{prefix}'
  outdir = './tmp'
  pseudo_dir = '{"./pp_nc" if nc else PSEUDO + "/" + fct}'
  tprnfor = .true.
  tstress = .true.
  verbosity = 'high'
  etot_conv_thr = 1e-5
  forc_conv_thr = 1e-4
/
&SYSTEM
  ibrav = 2
  celldm(1) = {a_ang / BOHR:.6f}
  nat = 10
  ntyp = 4
  ecutwfc = {ecut}
  ecutrho = {(4 if nc else 8)*ecut}
{occ}{sys_extra}{spin}{extra}/
&ELECTRONS
  conv_thr = 1e-9
  mixing_beta = 0.3
/
{ions}{cell}{species}ATOMIC_POSITIONS alat
{pos}
{kblock}{hub}"""

if __name__ == "__main__":
    B, calc, mag = sys.argv[1:4]
    kw = {}
    for a in sys.argv[4:]:
        k_, v = a.split("=")
        kw[k_] = {"soc": lambda s: s == "1", "U": lambda s: tuple(map(float, s.split(","))), "prefix": str}.get(k_, float if k_ in ("a_ang", "x") else int)(v)
    print(pw_input(B, calc, mag, **kw))
