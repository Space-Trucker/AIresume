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
  1. The k=2 grid was validated only at the PBE+U level. (Since checked for the HSE06 band edges: k = 4 moves them by at most 0.02 eV; see the exact-exchange section.)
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

## Prior art check (verified 2026-12-23; full texts read where reachable)
Corrections to earlier notes: PRB 77, 115101 is by **K.-W. Lee & W. E. Pickett**, not "Das et al.". arXiv:0905.4199 is by **V. Pardo & W. E. Pickett**.

| Paper | What it says about Sr2CrRuO6 | Verified from |
|---|---|---|
| Lee & Pickett, PRB 77, 115101 (2008), arXiv:0712.4308 | LSDA (FPLO), experimental Sr2CrOsO6 structures. Zero-gap semimetal without U; band insulator with U on Ru ≥ 0.5 eV; compensated at all U. With SOC: spin 0.025 μB, orbital −0.020 μB, net about 0.005 μB. "Not yet synthesized in ordered form"; proposes high-T synthesis or layer-by-layer epitaxy. R-3 distorted structure lower than cubic by 145 meV. | full text (arXiv PDF) |
| Mandal, Felser, Greenblatt & Kübler, PRB 78, 134431 (2008), arXiv:0807.4689 | Fm-3m, a = 7.903 Å; "magnetic insulator", M_tot = 0.0 μB. Calculated T_C = 577 K (same method: 881 K for Sr2CrOsO6, measured 725 K). "Our attempts to prepare this phase under ambient pressure have not been successful." | full text (arXiv PDF) |
| Pardo & Pickett, arXiv:0905.4199 (2009) | One sentence: "Sr2CrRuO6 is calculated to be an antiferromagnetic insulator." | full text (arXiv PDF) |
| X. Li, X. Wu, Z. Li & J. Yang, PRB 92, 125202 (2015) | Abstract: A2CrMO6 (A = Ca, Sr, Ba; M = Ru, Os) predicted to be "asymmetric antiferromagnetic semiconductors": compensated, with room-temperature magnetic order and large spin polarization at the band edges. | abstract only (OpenAlex); APS full text blocked by a bot check |
| X. Li & J. Yang, Natl. Sci. Rev. 3, 365 (2016) | A subagent reported that it calls A2CrRuO6 "half semiconductors" (both edges in one spin channel) and A2CrOsO6 bipolar. | **not verified**: the abstract does not say it; the PDF is behind a Cloudflare challenge |
| Chen et al., Commun. Comput. Phys. 13, 526 (2013) | 406-compound Sr2BB'O6 screen; A2CrRuO6 are half-metallic AFM candidates, nearly Mott insulators with +U | subagent, abstract level |
| Hou et al., arXiv:2504.09447 (2025) | LaMn2SbO6: compensated magnetic semiconductor, gap 1.57 eV; experimental T_N about 48 K, so not room temperature | full text (arXiv PDF) |
| Solaiappan et al., J. Mater. Chem. C 13, 22384 (2025) | Ca2CrRuO6 (experiment): antisite disorder vs Cr–O–Ru superexchange | subagent, abstract level |
| ScienceDirect S0304885321003115 | Sr2CoRuO6, **not** Sr2CrRuO6 (an earlier note cited it wrongly) | subagent, metadata |

### Verdict on novelty
- **Already published:**
  - compensation surviving SOC, an insulating gap with U, and T_C above room temperature (Lee & Pickett 2008; Mandal et al. 2008);
  - a room-temperature compensated semiconductor with spin-polarized band edges (Li et al. 2015).
  - The unipolar (same-spin-edge) character is therefore at least anticipated by Li et al. 2015. Their functional, gaps and edge channels could not be checked without the full text.
- **Not found anywhere:**
  1. A computed Cr/Ru antisite energy (ours: 0.955 eV per pair, PBE+U, 25% disorder).
  2. An explicit HSE06 band-edge table in Luttinger-compensated terms. This may exist inside Li et al. 2015.
  3. Bulk experimental data on ordered Sr2CrRuO6. There is one failed ambient-pressure attempt (Mandal 2008), and only conference abstracts on "ordered SrRu0.5Cr0.5O3" films (Yamada, Chikamatsu, Hasegawa, U. Tokyo, JSAP 2015–16; data not retrieved).
- **Gap in our own validation (since closed):** our first calculations used cubic Fm-3m, while Lee & Pickett find R-3 tilting lowers the energy by 145 meV. The tilt check below shows the edges stay unipolar in R-3.

## Octahedral tilt check (R-3 vs cubic)
Lee & Pickett (2008) found an R-3 (a-a-a-) tilted structure lower than cubic by 145 meV (unit not stated; LSDA at the experimental Sr2CrOsO6 structure, not relaxed). Tested in `rhombo/`, all with NC PseudoDojo and ecut 90 Ry. Energies below are per 10-atom cell (one Sr2CrRuO6 formula unit); the earlier "meV/f.u." figures in this section were per perovskite unit (half a cell) and are restated here. "Tilt" = (180° − Cr–O–Ru)/2.
- **PBE+U** (U_Cr = 3, U_Ru = 1.5 eV), k = 4, full vc-relax of both structures:
  - A 6° seed relaxes to a stable **6.6° tilt** (Cr–O–Ru 166.8°) with Cr–O 1.986 Å.
  - The tilted structure is **62 meV per cell below cubic** (31 meV per perovskite unit; relaxed cubic a = 7.851 Å). k-convergence at these geometries: −116 (k = 2), −62.2 (k = 4), −61.6 meV (k = 6). **A k = 2 grid overstates the tilt gain by about 54 meV per cell.**
  - Both structures have opposite-spin (bipolar) edges at this U:

  | Structure | Gap (eV) | Hole window (eV) |
  |---|---|---|
  | R-3 | 0.84 | 0.18 |
  | cubic | 0.79 | 0.16 |

- **HSE06** (k = 2, nq = 2) at the PBE+U-relaxed geometries:

  | Structure | Gap (eV) | Edges | Hole window (eV) | Electron window (eV) | Net moment (μB) |
  |---|---|---|---|---|---|
  | R-3 (6.6° tilt) | 2.07 | **unipolar** (both spin-down) | 0.30 | 1.12 | 0.00 |
  | cubic | 2.01 | **unipolar** | 0.33 | 1.12 | 0.00 |

  - This cubic result reproduces the earlier PAW-geometry HSE06 run: gap 2.02 eV, hole window 0.32 eV.
  - ~~With HSE06, the cubic structure is 36 meV/f.u. lower than the PBE+U-relaxed R-3 geometry.~~ **Withdrawn:** this compared runs in different symmetry settings, which carry an offset of about 7 mRy (see below).

## HSE06 relaxation (`rhombo/`, k = 2, nq = 2, ecutfock 120 Ry)
- **Variable-cell relaxation is not possible in this setup.**
  - QE does not implement the stress for `ecutfock` < `ecutrho` (INPUT_PW). Confirmed here: at the R-3 PBE+U geometry QE printed P = +71 kbar, but the energy change on a 0.9% expansion at fixed fractional coordinates gives P ≈ −57 kbar (opposite sign).
  - pw.x also crashed whenever the cell changed between ionic steps (segfault in the ACE re-initialisation; "incompatible FFT grid" on restart).
  - Used instead: fixed-cell relaxations at several volumes, with an equation-of-state fit.
- **Cubic E(V)** (O position relaxed at each volume; files `cub_ev_*.out`, fit `fit_cub.txt`):

  | Lattice scale vs PBE+U | V (bohr³) | E (Ry) |
  |---|---|---|
  | 0.98 | 768.39 | −706.012584 |
  | 0.99 | 792.15 | −706.019064 |
  | 1.00 | 816.40 | −706.016502 |

  - Birch–Murnaghan (B′ = 4.5): **V0 = 797.0 bohr³, a = 7.788 Å** (0.8% below PBE+U), B0 = 178 GPa. Relaxing at V0 reproduces the fitted E0 to 0.003 mRy.
  - At V0: Cr–O 1.965 Å, Ru–O 1.929 Å. HSE06 shortens Ru–O relative to PBE+U (1.955 Å).
- **R-3 at the same volume** (PBE+U cell shape, scaled; `r3_ev_v0.out`): four BFGS steps.
  - The tilt survives: Cr–O–Ru 167.25° (tilt 6.4°), Cr–O 1.979 Å, Ru–O 1.940 Å.
  - Stopped with 0.0056 Ry/bohr total residual force (about 0.06 eV/Å per O). The energy changed by 0.04 mRy per step, and the motion was along the soft tilt coordinate.
- **Symmetry-setting artifact in the HSE06 total energy.**
  - The relaxed cubic structure with a 0.5° tilt (R-3, 6 symmetry operations) gives E = −706.011995 Ry, **7.25 mRy above** the same structure in Fm-3m (48 operations). Yet the Γ eigenvalues agree to 0.02 eV and the Fock terms to 0.07 mRy.
  - Identical with k-point pools instead of band groups, so this is not a parallelization problem.
  - PBE+U shows no such offset (−0.05 mRy).
  - A no-symmetry run gives the same eigenvalues (to 0.1 meV), but its outer-loop energies wander by about ±25 mRy, so it cannot serve as a reference.
  - **Consequence:** HSE06 energies can only be compared within one symmetry setting. The cubic E(V) points share one setting (Fm-3m), so V0 is unaffected.
- **Tilt energy within the R-3 setting** (k = 2): E(R-3 relaxed) − E(cubic + 0.5°) = **−2.45 mRy = −33 meV per cell**; the tilt is favoured.
  - The forces agree. At 0.5° they push away from cubic (0.0004 Ry/bohr per O); at 7.8° they restore weakly (0.0018 Ry/bohr).
  - A quartic double well through these forces gives a depth of about −2.9 mRy.
  - Caveat: in PBE+U the k = 2 grid overstates this energy by about 54 meV per cell, which is larger than the HSE06 value itself.
- **k = 4 check** (same setting, at the k = 2 geometries; `cub_tilt05_k4.out`, `r3_v0_k4.out`): E(R-3) − E(cubic + 0.5°) = **+0.10 mRy = +1.4 meV per cell**. As in PBE+U, the k = 2 tilt gain was mostly a k-sampling artefact.
  - The forces still favour a small tilt. At 0.5° they push away from cubic (0.0002 Ry/bohr per O); at 7.8° they restore (0.0034 Ry/bohr).
  - A quartic double well through these forces gives a depth of about −1.1 mRy (−15 meV per cell), with its minimum near Cr–O–Ru ≈ 171°. It predicts E(7.8°) ≈ E(cubic), as found directly (to 0.14 mRy). With only two force points, this is rough.
  - At k = 4 the cubic structure still has an along-bond force of 0.0026 Ry/bohr per O (R-3: 0.0006). Re-relaxing at k = 4 would lower both energies slightly, the cubic one more.
  - **Result:** in HSE06 the tilt instability is shallow, roughly a quarter of the PBE+U value (−62 meV per cell at k = 4).
- **Band edges at the HSE06-relaxed geometries** (V0):

  | Structure | Gap (eV) | Edges | Hole window (eV) | Electron window (eV) | Net moment (μB) |
  |---|---|---|---|---|---|
  | R-3 (Cr–O–Ru 167.25°) | 2.16 | **unipolar** (both spin-down) | 0.22 | 1.21 | 0.00 |
  | cubic | 2.13 | **unipolar** (both spin-down) | 0.23 | 1.21 | 0.00 |

  - At k = 4 (same geometries) the edges move by at most 0.02 eV: R-3 gap 2.19 eV, windows 0.23 / 1.22 eV; cubic + 0.5° gap 2.14 eV, windows 0.25 / 1.23 eV.
- **Conclusion:** the HSE06 result is robust to tilt and relaxation: unipolar edges, exact compensation, gap of about 2.1 eV, and electron window of about 1.2 eV. The hole window shrinks from about 0.3 to about 0.22 eV once HSE06 sets the bond lengths. At k = 4 a small tilt is at most weakly favoured (about −15 meV per cell; PBE+U: −62). Experimentally, the sister compound Sr2CrOsO6 is cubic at room temperature and R-3 at low temperature. The size of the gap depends strongly on the exact-exchange fraction; the unipolar edges do not (next section).

## Exact-exchange fraction check (`rhombo/cub_v0_ax*.out`)
- Question: is the unipolar result an artefact of HSE06's 25% exact exchange?
- Setup: the HSE06-relaxed cubic structure at V0 (Fm-3m), k = 2, nq = 2, ecutfock 120 Ry.
  - Only `exx_fraction` (α) changes. The screening length stays at the HSE06 value, and the geometry is not re-relaxed.
  - The α = 0 row is the plain-PBE stage of the same run: the SCF before exact exchange is switched on, read from the output truncated at the first "EXX: now go back".

  | α | Gap (eV) | Edges | Hole window (eV) | Electron window (eV) | Absolute moment (μB/cell) |
  |---|---|---|---|---|---|
  | 0 (plain PBE) | 0.17 | unipolar | 0.24 | 0.93 | 5.08 |
  | 0.10 | 0.88 | unipolar | 0.28 | 1.10 | 5.45 |
  | 0.15 | 1.28 | unipolar | 0.27 | 1.15 | 5.58 |
  | 0.20 | 1.70 | unipolar | 0.25 | 1.19 | 5.68 |
  | 0.25 (HSE06) | 2.13 | unipolar | 0.23 | 1.21 | 5.77 |
  | 0.30 | 2.57 | unipolar | 0.21 | 1.22 | 5.84 |

  - Both edges are spin-down, and the net moment is 0.00 μB, at every α.
- **Unipolarity does not depend on α.** Plain PBE at the PBE+U geometry agrees: gap 0.13 eV, windows 0.28 / 0.85 eV (PBE stage of `runs/Ru_FiM_nc_hse_k2.out`).
- **The gap does.** It rises by about 0.4 eV per 0.05 of α, from 0.17 eV (PBE) to 2.57 eV. The 2.1 eV HSE06 gap is therefore not a firm prediction.
  - At α = 0 the k = 2 grid may miss the true band extrema. Lee & Pickett found a zero-gap semimetal in LSDA.
- **The hole window**, the smaller of the two, stays at 0.21–0.28 eV (8–11 k_BT at 300 K). Above α = 0.10 it shrinks slowly; a straight line through the last two points reaches zero only near α ≈ 0.75.
- **k-check:** at k = 4 (cubic + 0.5°, `cub_tilt05_k4.out`) the HSE06 edges move by at most 0.02 eV: gap 2.14 eV, windows 0.25 / 1.23 eV.
- **Where the method still matters: PBE+U.** With U_Cr = 3 eV, PBE+U gives bipolar edges for U_Ru ≤ 1.5 eV (Results table, same geometry).
  - Only the valence-band maximum flips. As U_Ru goes from 0.5 to 3 eV, the spin-up valence top moves down by 0.45 eV, so it is Ru-derived. The spin-down top moves by less than 0.01 eV (`runs/Ru_FiM_scf*.out`).
  - Signed hole window (spin-down top − spin-up top): −0.37 eV (U_Ru = 0.5), −0.18 eV (1.5), +0.08 eV (3.0). It changes sign near U_Ru ≈ 2.5 eV.
  - This is not a pseudopotential effect: the NC set reproduces the U_Ru = 3 eV result (0.077 / 1.03 eV, `runs/Ru_FiM_nc_k2_UB3.0.out`).
  - A larger U on 3d Cr than on 4d Ru is the usual choice, so this is a genuine method dependence, not a set-up error.
  - Hybrids apply the same exchange to both ions and give unipolar edges at every α. PBE+U with U_Cr = 3 eV gives them only if U_Ru ≳ 2.5 eV.
- **Next check that would settle it within DFT+U:** first-principles U_Cr and U_Ru from linear response (QE `hp.x`).
- **Not done:**
  - spin–orbit coupling on the band edges (the PBE+U SOC run checked only the moment);
  - re-relaxing at each α;
  - varying the screening length.
