# Room-temperature compensated (LCM) magnetic semiconductor search

Candidates: the d3/d3 double perovskites Sr2CrOsO6 and Sr2CrRuO6 (Fm-3m, rock-salt B-site order).
Method: Quantum ESPRESSO 7.4.1, PBE+U (ortho-atomic), pslibrary 1.0.0 PAW, 10-atom cell, ecut 60/480 Ry.
Inputs are made by `make_inputs.py` and spin windows come from `analyze.py`. The raw outputs are in `runs/`.

## Results (Cr and B antiparallel, U_Cr = 3 eV)

| Compound | a (Å, relaxed) | U_B (eV) | Gap (eV) | Edges | Hole / electron window (eV) |
|---|---|---|---|---|---|
| Sr2CrOsO6 | 7.883 | 0.5 | 0.56 | bipolar | 1.14 / 1.16 |
| Sr2CrOsO6 | | 1.5 | 0.83 | bipolar | 0.92 / 1.10 |
| Sr2CrOsO6 | | 3.0 | 1.21 | bipolar | 0.63 / 1.01 |
| Sr2CrRuO6 | 7.852 | 0.5 | 0.57 | bipolar | 0.37 / 1.13 |
| Sr2CrRuO6 | | 1.5 | 0.79 | bipolar | 0.18 / 1.09 |
| Sr2CrRuO6 | | 3.0 | 1.02 | unipolar (marginal) | 0.08 / 1.02 |

- Without spin–orbit coupling (SOC), the net moment is 0.00 μB in both compounds.
- The ferrimagnetic state is about 270 meV per magnetic ion below the ferromagnetic state (U_B = 1.5). This is consistent with the measured T_C of 725 K for Sr2CrOsO6.
- With SOC (k = 6, U_B = 1.5), the residual net spin moment is −0.20 μB/f.u. for Os and −0.02 μB/f.u. for Ru. Orbital moments were not computed.

## Verdict
- Sr2CrOsO6 is a known, synthesized room-temperature compensated ferrimagnetic semiconductor (Das et al., PRB 77, 115101 (2008); Meetei et al., Sci. Rep. 5, 15010 (2015)).
  - Its band edges are bipolar.
  - SOC breaks the compensation.
- Sr2CrRuO6 stays nearly compensated under SOC.
  - Its edges are bipolar at U_B ≤ 1.5 and only marginally unipolar at U_B = 3.
  - Reported B-site antisite disorder is the main obstacle to making it.
- We found no new, robust, unipolar room-temperature LCM semiconductor.

## HSE06 check of Sr2CrRuO6
- PAW attempts did not finish on 4 CPUs.
  - k=4: ran out of memory (`runs/Ru_FiM_hse_k4_OOM.out`).
  - k=2: no exact-exchange iteration finished within 2 hours (`runs/Ru_FiM_hse_k2_timeout.out`).
- Switched to norm-conserving pseudopotentials, which make exact exchange about 100x faster.
  - These are the PseudoDojo v0.4 scalar-relativistic ONCVPSP inputs (`pseudo_nc/*.in`), regenerated as UPF with oncvpsp.x (github.com/oncvpsp/oncvpsp, libxc stub, PBE).
  - ecutwfc 90 Ry; k = 2x2x2 unshifted, which contains Γ, X and L, where the edges sit.
- Validation with PBE+U (U = 3/3, k=2):

  | Pseudopotentials | Gap (eV) | Hole window (eV) | Electron window (eV) | Edges |
  |---|---|---|---|---|
  | Norm-conserving | 0.966 | 0.077 | 1.026 | unipolar |
  | PAW | 1.017 | 0.073 | 0.987 | unipolar |
  | PAW at k=8 | 1.020 | 0.079 | 1.021 | unipolar |

- HSE06 result (no +U, FiM, `runs/Ru_FiM_nc_hse_k2.out`):

  | Spin | VBM (eV) | CBM (eV) |
  |---|---|---|
  | up | 9.800 (X) | 13.253 (Γ) |
  | down | 10.120 (X) | 12.138 (L) |

  - The gap is 2.02 eV and both edges are spin-down, so the edges are unipolar.
  - The hole window is 0.32 eV and the electron window 1.11 eV.
  - Net moment: 0.00 μB per cell (absolute 5.79). Ru moment +1.60 μB.
- With HSE06, FM lies above FiM by 0.0388 Ry = 0.528 eV per cell, about 264 meV per magnetic ion (FM total moment 6.00 μB).
  - This matches PBE+U (266 meV), so strong antiferromagnetic Cr–Ru coupling survives with the hybrid functional.

### Verdict after HSE06
- In ordered Sr2CrRuO6, HSE06 strengthens the unipolar result instead of removing it.
  - Both band edges are in the same spin channel, with a hole window of 0.32 eV (PBE+U at U = 3 eV gave 0.08 eV).
  - The gap is 2.0 eV, the compensation is exact without spin–orbit coupling, and the spin–orbit residual from PBE+U is about 0.02 μB.
- On the computational side, this makes ordered Sr2CrRuO6 a candidate unipolar Luttinger-compensated magnetic semiconductor with strong exchange.
- Caveats:
  1. The k=2 grid was validated only at the PBE+U level.
  2. HSE06 was not combined with spin–orbit coupling.
  3. T_C was not computed. The exchange energy is only an indicator.
  4. The main open issue is experimental: reported Cr/Ru antisite disorder. An antisite-energy calculation, and ordered growth such as layer-by-layer films, are the next steps.

## Cr/Ru antisite energy (Sr2CrRuO6)
- Setup: 40-atom conventional cell (4 f.u.); one nearest-neighbour Cr/Ru pair swapped, so 25% of B sites are disordered.
  - PBE+U (U_Cr = 3, U_Ru = 1.5 eV), NC PseudoDojo, ecut 90 Ry, k = 2x2x2, fixed cell, ions relaxed (`antisite/`).
- The ordered reference cell needed no relaxation (forces below the threshold).
- Spin choice in the swapped cell (unrelaxed):

  | Spins of the swapped atoms | Energy vs ordered (eV per pair) |
  |---|---|
  | follow the site they moved onto (AFM to their new neighbours) | 1.30 |
  | follow the element | 1.41 |

- Relaxation of the site-spin configuration:

  | Ionic step | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
  |---|---|---|---|---|---|---|---|---|
  | ΔE (eV per pair) | 1.304 | 1.158 | 1.048 | 1.048 | 1.019 | 0.995 | 0.972 | 0.957 |
  | Total force (Ry/bohr) | 0.117 | 0.072 | 0.049 | 0.039 | 0.030 | 0.019 | 0.008 | — |

  - Container restarts cut it off twice. It was finished with `antisite/resume_relax.sh`; the segments are `swap_site_relax1.out`, `swap_site_relax2.out` and `swap_site_relax3.out`.
  - **Converged** (BFGS converged, total force 0.0018 Ry/bohr): **ΔE = 0.955 eV per antisite pair** (E_swap = −2863.63486567 Ry, E_ordered = −2863.70509308 Ry).
  - The swapped cell keeps a small net moment of 0.22 μB per cell, a local imbalance around the defect pair.
- Interpretation:
  - 0.955 eV per pair is a large ordering driving force at this dense concentration. The ground state strongly favours rock-salt Cr/Ru order.
  - Reported disorder in bulk Sr2CrRuO6 is therefore more likely kinetic, set by the synthesis, than thermodynamic. This suggests long annealing below the order–disorder transition, or ordered epitaxial growth.
  - Caveats: high defect concentration and an isolated antisite not computed; no configurational entropy or order–disorder T computed; PBE+U only; the cell was not relaxed.

## Prior art check (web search, 2026-12-23)
- **The core finding is not new.** Other groups predicted a compensated (near-zero net moment, SOC included) Sr2CrRuO6 in 2007–2009:
  - Das, De Raychaudhury & Saha-Dasgupta, PRB 77, 115101 (2008), arXiv:0712.4308. They call Sr2CrRuO6 a "half (semi)metallic antiferromagnet". With SOC, the net moment practically vanishes because the Ru spin and orbital changes cancel. They found it semimetallic and noted it had not been made in ordered form.
  - Lee & Pickett, "Compensated magnetism by design in double perovskite oxides", arXiv:0905.4199 (2009). They calculate isovalent Sr2CrRuO6 to be an antiferromagnetic insulator.
  - arXiv:0807.4689 (2008) also calls it a magnetic insulator, gapless in one spin channel.
  - Whether it is a semimetal or an insulator depends on the functional; with no U it is metallic, consistent with our plain-PBE step.
- **Already a "Luttinger-compensated" magnetic semiconductor in the literature:** LaMn2SbO6, a synthesized double perovskite (arXiv:2504.09447, CPL 42, 070712 (2025)). Its ordering temperature was not checked here.
- **Not found in this search** (so possibly new, but not proven):
  1. A hybrid-functional (HSE06) band-edge analysis of ordered Sr2CrRuO6 in Luttinger-compensated terms: same-spin (unipolar) edges, 0.32 eV hole and 1.11 eV electron spin windows.
  2. A computed Cr/Ru antisite energy (0.955 eV per pair) for Sr2CrRuO6.
  3. Any experimental report of ordered Sr2CrRuO6. Closest analogue: Ca2CrRuO6 (J. Mater. Chem. C 2025, d5tc02498f), with about 20% antisite disorder and ferrimagnetic order at about 195 K.
- Limits: web search only, with no access to arXiv full-text search, Google Scholar, or a citation index. Papers citing Das 2008 or Lee & Pickett 2009 should be checked before claiming novelty.
