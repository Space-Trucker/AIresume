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
- With first-principles (linear-response) U_Cr = 5.11 eV and U_Ru = 3.99 eV, Sr2CrRuO6 is bipolar: gap 1.33 eV, windows 0.11 / 1.09 eV (see Linear-response U).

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
  5. PBE+U with first-principles U (U_Cr = 5.11, U_Ru = 3.99 eV) gives bipolar edges, with the spin-up valence top 0.11 eV higher. The disagreement comes down to how deep the occupied Cr t2g band lies; see Linear-response U.
  6. Self-consistent DFT+U+V (U_Cr 5.95, U_Ru 4.75, V 1.29 / 1.20 eV) is bipolar as well, by 0.07 eV (marginal: unipolar for U_Ru ≳ 5.3 eV). The two Hubbard functionals put the filled Cr t2g band about 1 eV deeper than HSE06 does; see DFT+U+V.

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
  4. Any first-principles Hubbard parameters for Sr2CrRuO6, or its Ca and Ba analogues: no linear-response U and no DFT+U+V (checked 2026-12-24). OpenAlex finds four works that mention Sr2CrRuO6 (Lee & Pickett 2008, Mandal et al. 2008, a 2012 A2CrFeO6 paper, a 2023 high-throughput oxygen-vacancy study), none with extended Hubbard terms. arXiv, Crossref, web searches and the Materials Cloud U+V datasets (Li-containing Fe/Mn compounds; 28 Ni/Mn/Fe materials) give nothing.
- **Gap in our own validation (since closed):** our first calculations used cubic Fm-3m, while Lee & Pickett find R-3 tilting lowers the energy by 145 meV. The tilt check below shows the edges stay unipolar in R-3.

### Next-step check (2026-12-25): which further computations already exist
| Possible next computation | Already done here | Already done elsewhere | Verdict |
|---|---|---|---|
| Valence-band photoemission fingerprint | Orbital projections and Cr t2g band centres for HSE06 (k = 2), PBE+U, linear-response U and U+V (`hubbard_lr/`, `hubbard_uv/`). HSE06 k = 4 wavefunctions are on disk (`rhombo/tmp/cub_tilt05_k4.save`). | No photoemission on ordered Sr2CrRuO6 or SrCr0.5Ru0.5O3 found. Resonant PES on SrRu0.9Cr0.1O3 films finds Cr t2g hybridized with Ru t2g, in a metallic Ru4+ host (Kurita et al., arXiv:1509.03804). At Al Kα the Cr 3d cross-section is about 10× smaller than Ru 4d (Brar et al., arXiv:2210.16036), so the Cr band needs resonant (Cr 2p→3d) PES. | Only post-processing was left. Done: see Photoemission fingerprint. |
| GW or DFT+DMFT | — | None found for Sr2CrRuO6, Sr2CrOsO6 or Ca2CrOsO6. | Would be new. One-shot G0W0 inherits the PBE+U-versus-hybrid starting-point ambiguity, and self-consistent GW or DMFT is beyond this machine. |
| Screening for other room-temperature LCM semiconductors | — | Cui, Liu, Delin & Wang, arXiv:2606.00409 (2026): 37,163 Materials Project magnets give 11 LCFs, all insulating. With a 0.10 eV window of 100% polarization, none has same-spin edges on both sides: AlFeO3 and Co2SiO4 qualify on both sides, but with opposite spins. Guo et al., arXiv:2502.18136 (PRB 2025): Mn(CN)2 and Co(CN)2 (bipolarized). Wang et al., arXiv:2411.04481 (2024): 19 ferrimagnetic semiconductors with net moments. Vals ledger: YBaMnFeO5 and KV[Cr(CN)6], with an oxide "trilemma" (room-temperature order, sublattice inequivalence fixed by chemistry, eV-scale edge windows). Sr2CrRuO6 appears neither in Cui et al. nor in the ledger. | A new broad screen would largely repeat Cui et al. A targeted screen of ordered d3/d3 (or other isoelectronic) double perovskites missing from the Materials Project's magnetic set would not. |
| T_C | Exchange energy only (FM − FiM, PBE+U and HSE06) | Mandal et al. 2008: T_C = 577 K (the same method gives 881 K for Sr2CrOsO6, measured 725 K). | Done elsewhere. |
| Materials-database entries | — | Not queried: the Materials Project, OQMD, JARVIS and Alexandria hosts are outside this environment's network allowlist. | Unverified directly. |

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
- **Linear-response U (next section):** U_Cr = 5.11 and U_Ru = 3.99 eV. PBE+U then stays bipolar, because U_Cr this large pushes the occupied Cr t2g band below O 2p.
- **Not done:**
  - spin–orbit coupling on the band edges (the PBE+U SOC run checked only the moment);
  - re-relaxing at each α;
  - varying the screening length.

## Linear-response U (`hubbard_lr/`)
- Question: which U values do first principles give for Cr 3d and Ru 4d, and does PBE+U with them agree with the hybrids (unipolar edges)?
- Method: density-functional perturbation theory for U, QE 7.4.1 `hp.x` (Timrov, Marzari & Cococcioni, PRB 98, 085127 (2018) and PRB 103, 045141 (2021)).
  - Same PAW set, ortho-atomic projectors and cubic PBE+U geometry (a = 7.8525 Å) as the Results table. k = 4, q = 2×2×2 (3 irreducible q-points), `conv_thr_chi` = 1e-6.
  - Ground state: a smearing SCF, then a fixed-occupation SCF (the `hp.x` recipe for magnetic insulators), then `hp.x` (`run_lr.sh`).
  - Self-consistent in U: each U_out becomes the next U_in, until both change by less than 0.1 eV. The structure is not re-relaxed between iterations.

  | Iteration | U_in Cr / Ru (eV) | U_out Cr / Ru (eV) |
  |---|---|---|
  | 0 | 3.00 / 1.50 | 5.46 / 4.02 |
  | 1 | 5.46 / 4.02 | 5.07 / 3.99 |
  | 2 | 5.07 / 3.99 | **5.11 / 3.99** |

  - Every perturbation (2 atoms × 3 q-points) converged to a residue below 1e-6, with no warnings. Each `hp.x` run took 42–68 min on 4 cores (`hp_it*.out`, `hub_it*.dat`, `lr.log`).
- Band edges at these U (k = 8, smearing as in the Results table; `final_k8.out`, `lrU_*.out`, `extra.log`). W is the signed hole window, spin-down valence top − spin-up valence top; W > 0 means unipolar.

  | U_Cr / U_Ru (eV) | Geometry | Gap (eV) | Edges | W (eV) | Electron window (eV) |
  |---|---|---|---|---|---|
  | **5.11 / 3.99** | PBE+U | 1.33 | bipolar | −0.11 | 1.09 |
  | 5.11 / 3.99 | HSE06 (a = 7.788 Å) | 1.36 | bipolar | −0.21 | 1.18 |
  | 4.61 / 3.99 | PBE+U | 1.32 | bipolar | −0.12 | 1.06 |
  | 5.61 / 3.99 | PBE+U | 1.34 | bipolar | −0.10 | 1.12 |
  | 5.11 / 3.49 | PBE+U | 1.23 | bipolar | −0.18 | 1.13 |
  | 5.11 / 4.49 | PBE+U | 1.42 | bipolar | −0.04 | 1.04 |

  - The net moment is 0.00 μB in every run (absolute moment 5.82–5.90 μB per cell). The k = 4 ground states give the same edges to 0.01 eV.
- **Result: with first-principles U, PBE+U is bipolar.** The spin-up valence top lies 0.11 eV above the spin-down top (0.21 eV at the HSE06 geometry).
  - The conduction-band minimum is spin-down in every run, 1.0–1.2 eV below the spin-up one, as in PBE and the hybrids. Only the valence side is in dispute.
  - The result holds for ±0.5 eV on either U. Near the computed values W depends almost only on U_Ru (+0.14 eV per eV; U_Cr: +0.015 eV per eV). It would turn positive only for U_Ru ≳ 4.8 eV (linear extrapolation), 0.8 eV above the computed value.
  - The earlier threshold (U_Ru ≈ 2.5 eV) applied only at U_Cr = 3 eV. At U_Ru ≈ 3 eV, raising U_Cr from 3 to 5.1 eV lowers W by about 0.3 eV (extrapolating the U_Ru = 3.49 eV run).
- **Why the methods disagree.** Löwdin projections of the two valence tops (`projwfc.x`; `band_character.py`, `band_character.txt`):

  | Method | Spin-down valence top | Spin-up valence top |
  |---|---|---|
  | HSE06 (HSE06 geometry, k = 2) | X: O 2p 0.53, Cr t2g 0.44 | X: O 2p 0.66, Ru t2g 0.32 |
  | PBE+U, U = 3.0 / 0.5 and 3.0 / 3.0 | X: O 2p 0.56–0.58, Cr t2g 0.41 | X: O 2p 0.59–0.70, Ru t2g 0.28–0.39 |
  | PBE+U, U = 5.11 / 3.99 (linear response) | Γ: O 2p 1.00 | X: O 2p 0.74, Ru t2g 0.23 |

  - At U_Cr = 5.1 eV the occupied Cr t2g band sinks below the O 2p band. The spin-down valence top becomes a non-bonding O 2p state at Γ, which is why W stops depending on U_Cr.
  - In HSE06, and in PBE+U at U_Cr = 3 eV, the spin-down top is a Cr t2g–O 2p state.
  - Experiment on the closest analogue favours the second picture. In LaCrO3 (also Cr3+ in corner-sharing octahedra), valence-band photoemission finds a "Cr 3d t2g-derived top of the valence band" (Zhang, Du, Sushko, …, Chambers, arXiv:1502.01404, abstract read). They reproduce it with DFT+U at U = 3.0 eV, in their own code and projectors. This is an analogue, not a measurement on Sr2CrRuO6.
- **Reading:** the linear-response check does not settle the question in favour of unipolar edges. It narrows the disagreement to one physical question: how deep the occupied Cr t2g band lies relative to O 2p.
  - Linear-response U is defined from the curvature of the total energy, not fitted to spectra. For strongly covalent oxides the method's developers add intersite terms (DFT+U+V), which `hp.x` can also compute.
  - Experimentally, valence-band or resonant (Cr 2p→3d) photoemission on ordered material would decide it, as it did for LaCrO3.
- **Not done:** q-grid convergence of U (2×2×2 only); re-relaxing the structure within the U cycle; spin–orbit coupling. DFT+U+V: next section.

## DFT+U+V (`hubbard_uv/`)
- Question: do intersite Cr–O and Ru–O terms (DFT+U+V) bring the Cr t2g–O 2p state back to the top of the spin-down valence band, as in HSE06? No earlier DFT+U+V work on this compound was found (Prior art check, item 4).
- Method: QE 7.4.1 `hp.x`, following its LiCoO2 U+V example. U acts on Cr 3d and Ru 4d, and V couples each of them to its six O 2p neighbours. O 2p is a Hubbard manifold but gets no on-site U.
  - Same geometry, PAW set, ortho-atomic projectors, k = 4, q = 2×2×2 and `conv_thr_chi` as the linear-response U.
  - `hp.x` perturbs Cr, Ru and O; O needs 4 irreducible q-points. Each `hp.x` run took 1.8–2.0 h on 4 cores.
  - The cycle starts from the U-only result with V ≈ 0. That ground state reproduces the U-only band edges to 0.002 eV.
  - Two set-up fixes (`gen_uv.py`):
    - `hp.x` requires the Hubbard atoms to be listed first, so Sr moved to the end.
    - Ru now sits at the equivalent site (−½, ½, ½) a. At (½, ½, ½) a three of its O neighbours lie outside the 3×3×3 block of cells searched for V partners, and `hp.x` wrote only three Ru–O bonds. The iteration-1 card was rebuilt from the iteration-0 values with all six bonds (`card_it1.txt`; `hp.x`'s own card is `card_it1_hpx.txt`). Iteration 1 then wrote all six bonds itself.

  | Iteration | U_Cr (eV) | U_Ru (eV) | V Cr–O (eV) | V Ru–O (eV) |
  |---|---|---|---|---|
  | start (U-only result) | 5.11 | 3.99 | 0 | 0 |
  | 0 | 5.96 | 4.70 | 1.27 | 1.20 |
  | 1 | **5.95** | **4.75** | **1.29** | **1.20** |

  - Converged: iteration 1 changed U by at most 0.05 eV and V by about 0.01 eV (`uv.log`, `hub_it*.dat`, `card_it*.txt`). `hp.x` also returns U(O 2p) = 8.7 eV, which is not applied.
- Band edges (k = 8, PBE+U geometry; `final_k8.out`, `uv_*.out`, `extra.log`). W = spin-down valence top − spin-up valence top.

  | Parameters | Gap (eV) | Edges | W (eV) | Electron window (eV) |
  |---|---|---|---|---|
  | **converged U+V** | 1.90 | bipolar | −0.07 | 0.85 |
  | U_Ru − 0.5 eV | 1.82 | bipolar | −0.14 | 0.88 |
  | U_Ru + 0.5 eV | 1.99 | bipolar (marginal) | −0.01 | 0.81 |
  | both V + 0.2 eV | 1.98 | bipolar | −0.08 | 0.81 |

  - The net moment is 0.00 μB in every run.
- **Result: DFT+U+V is bipolar too, but more narrowly than DFT+U.** The spin-up valence top lies 0.07 eV above the spin-down top; with U alone it was 0.11 eV.
  - W turns positive only for U_Ru ≳ 5.3 eV, about 0.6 eV above the computed value. A larger V makes W slightly more negative.
  - The spin-down valence top is still the pure O 2p state at Γ, and the spin-up top is the Ru t2g–O 2p state at X (O 2p 0.76, Ru t2g 0.22).
  - The conduction-band minimum is again the spin-down Ru t2g state (Ru t2g 0.64), 0.85 eV below the spin-up one.
- **Where the methods differ: the depth of the filled Cr t2g band.** Values relative to the spin-down valence top (`cr_t2g_depth.py`, `cr_t2g_depth.txt`):

  | Method | Cr t2g band centre (eV) | Spin-down valence top |
  |---|---|---|
  | HSE06 (k = 2) | −2.55 | Cr t2g–O 2p (Cr t2g 0.44) |
  | PBE+U, U_Cr = 3 eV | −2.57 | Cr t2g–O 2p (Cr t2g 0.41) |
  | PBE+U, linear-response U | −3.51 | O 2p |
  | PBE+U+V, linear-response U and V | −3.66 | O 2p |

  - Both Hubbard functionals with first-principles parameters put the filled Cr t2g band about 1 eV deeper than HSE06 does. Adding V does not undo this: U_Cr rises to 5.95 eV and the band sits slightly deeper still.
  - HSE06 places the band where PBE+U with U_Cr = 3 eV does. For LaCrO3, valence-band photoemission finds Cr t2g at the top of the valence band, and Zhang et al. (arXiv:1502.01404) reproduce it with DFT+U at U = 3 eV (their own code and projectors).
- **Reading:** the method dependence now splits cleanly into two families.
  - Hubbard functionals with linear-response parameters (U and U+V) give bipolar edges, by 0.07–0.11 eV.
  - Semilocal and hybrid functionals (PBE; HSE with α = 0.10–0.30) give unipolar edges, by 0.21–0.28 eV.
  - The deciding quantity, the position of the filled Cr t2g band, can be measured by valence-band or resonant (Cr 2p→3d) photoemission on ordered Sr2CrRuO6. The analogue LaCrO3 favours the hybrid picture.
  - Computationally, the next level would be a many-body method such as GW or DFT+DMFT.
- **Not done:** q-grid convergence; re-relaxing the structure with U+V; spin–orbit coupling.

## Photoemission fingerprint (`pes/`)
- Question: what would photoemission on ordered Sr2CrRuO6 see in each picture? In the hybrid picture Cr t2g sits at the valence-band top; in the Hubbard picture it sits about 1 eV deeper. No photoemission data exist on the ordered compound (Next-step check).
- Method (`aggregate_pdos.py`, `pes_fingerprint.py`): occupied Kohn–Sham PDOS from `projwfc.x` (Löwdin, both spins), aligned at the valence-band top and Gaussian-broadened.
  - Cr-resonant photoemission (Cr 2p→3d, on minus off resonance) ≈ the occupied Cr 3d PDOS, FWHM 0.4 eV.
  - Al Kα XPS and He II UPS: the PDOS weighted by Yeh–Lindau cross-sections per electron, FWHM 0.5 and 0.3 eV.
    - The values (`cross_sections_yeh_lindau.json`) were read from the galore 0.10.0 data files; galore's code was not run.
    - Sr d is left out, because its tabulated value refers to the 3d core level.
  - Runs:
    - HSE06 at k = 4: a new `projwfc.x` run on the saved `rhombo/cub_tilt05_k4` wavefunctions (cubic + 0.5° tilt). HSE06 at k = 2 as a check.
    - PBE+U at U_Cr = 3 eV, with U_Ru = 3 and 0.5 eV.
    - PBE+U with linear-response U, and DFT+U+V.
    - Compact PDOS tables are in `pes/pdos/`.
- Fingerprint (`pes_fingerprint.txt`, `pes_spectra.csv`, figure `pes_fingerprint.png`). Binding energies are below the valence-band top.

  | Method | Cr t2g centroid (eV) | Cr 3d weight in the top 1 eV | Near-top / deep Cr peak | Cr share of Al Kα / He II intensity |
  |---|---|---|---|---|
  | HSE06 (k = 4) | 2.56 | 31% | 0.84 | 7% / 9% |
  | PBE+U, U_Cr = U_Ru = 3 eV | 2.56 | 26% | 0.81 | 6% / 9% |
  | PBE+U, linear-response U | 3.51 | 13% | 0.24 | 6% / 9% |
  | DFT+U+V, linear response | 3.62 | 14% | 0.27 | 6% / 9% |

  - Near-top peak: the maximum of the Cr-resonant spectrum within 1.2 eV of the top. It lies 0.34–0.42 eV below the top in every method.
  - Deep peak: the maximum within 3.5–6 eV. It lies at 4.1–4.4 eV for HSE06 and PBE+U at U = 3 eV, and at 4.9–5.0 eV with linear-response parameters.
  - Checks: HSE06 at k = 2 gives 2.59 eV, 28% and 0.71. PBE+U with U_Ru = 0.5 eV gives 2.93 eV, 19% and 0.81.
- **Prediction:** resonant photoemission at the Cr 2p→3d edge separates the two pictures by a factor of about 3 in a number that does not depend on the intensity scale.
  - Hybrid picture: the Cr signal just below the valence-band top (about 0.4 eV) is nearly as strong as the deep Cr peak (ratio about 0.8).
  - Hubbard picture (linear-response U and U+V): the near-top Cr signal is about a quarter of the deep peak (ratio about 0.25), and the deep peak sits about 0.6 eV lower (about 5.0 eV versus 4.4 eV).
- **Off-resonance spectra cannot decide it.** Cr 3d gives only 6–9% of the Al Kα and He II intensity; Ru 4d dominates XPS and O 2p dominates UPS.
  - In He II UPS the two pictures differ in the O 2p-dominated top 2 eV: HSE06 peaks at 2.0 eV, while DFT+U+V shows a plateau at 0.3–1.5 eV. Those features also depend on other approximations.
- **Caveats:**
  - Kohn–Sham eigenvalues are not quasiparticle energies.
  - The model has no Cr multiplet or satellite structure (important for d3 Cr at the L edge), no matrix elements and no lifetime broadening.
  - It covers the ordered cubic structure only.
  - An experiment must locate the valence-band top from the leading edge of the off-resonance spectrum.

## Targeted double-perovskite screen (`screen/`, 2026-12-29)
- Question: are there other ordered double perovskites, absent from the Materials Project screen of Cui et al. (2026), that could be room-temperature, unipolar, Luttinger-compensated semiconductors?
- Method: a multi-agent workflow (`screen_workflow.js`) in three stages:
  - three independent designers: electron count with Goodenough–Kanamori coupling; synthesis and B-site order; band-edge level ordering;
  - an adversarial critic that removes or corrects entries and adds missed families;
  - a per-candidate literature check, run in batches.
  - Raw output: `screen_result.json` and `prior_art_all.json`. The prior-art entries are agent-gathered, from abstracts and search results unless marked as full text.
- 19 distinct designs. The critic removed 9 (4 of them duplicates) and added 2; 12 were checked against the literature.

  | Candidate | Pair | Outcome |
  |---|---|---|
  | Ca2CrRuO6 | Cr3+/Ru5+ d3/d3 | Synthesized (sol-gel, P21/n, about 20% antisite; Solaiappan et al., J. Mater. Chem. C 13, 22384 (2025)). Ferrimagnetic near 195 K, compensation point near 180 K, 0.1 μB/f.u. Below room temperature, but the only made Cr/Ru member, so it is **being computed** as a tilt probe (`ca2crruo6/`). |
  | CaSrCrRuO6 | Cr3+/Ru5+ | Not reported. Needs supercells for A-site disorder. |
  | Ba2CrRuO6, BaSrCrRuO6 | Cr3+/Ru5+ | Not synthesized; the ambient phase is probably hexagonal. Useful only as a lattice-expansion lever. |
  | NaLaCrRuO6 | Cr3+/Ru5+ | Not reported. A random Na/La A site would disorder the edges. |
  | Sr2Cr(Ru,Os)O6 | Cr3+/(Ru,Os)5+ | Not reported. Os brings an SOC moment (about 0.2x μB) and bipolar character. |
  | Ca2CrOsO6 | Cr3+/Os5+ | Made, 76% ordered, T_C ≈ 490 K, but net moment ≈ 0.2 μB (experiment and DFT+SOC). Not an exact LCM. |
  | NaSrCrIrO6 | Cr3+/Ir6+ | Ir6+ needs high O2 pressure. Risk of charge transfer to Cr4+/Ir5+. Computation only. |
  | LaSrCrReO6 | Cr3+/Re4+ | Electron doping of Sr2CrReO6 goes multiphase (Blasco et al. 2007). Strong Re SOC. |
  | LaSrCrTcO6 | Cr3+/Tc4+ | Radioactive Tc. Computation only. |
  | Sr2MoOsO6, Sr2TcReO6 | formal d3/d3 | Already computed as compensated half-metals (GGA(+U)). Fail the insulating requirement. |
  | Zn2CrRuO6 (LiNbO3-type) | Cr3+/Ru5+ | Never made. Bent bonds weaken the exchange. |
  | Removed by the critic | Sr2VReO6, LaSrCrMnO6, LaSrCoRuO6, K2MnRhO6, Ca2NiOsO6 | Respectively: SOC-entangled Re5+; T_N < 300 K and bipolar; measured long-range AFM below 85 K; no Rh6+ oxide and a computed half-metal; ferromagnetic, T_C 175 K. |

- **Result: no new family survives.** Within ordered double-perovskite oxides, Cr3+/Ru5+ (d3/d3) is the only combination that is equal-spin, antiparallel, gapped, SOC-safe and chemically plausible. Every other pairing fails on chemistry, coupling sign, metallicity, SOC or radioactivity.
- **Two prior-art updates on our compound:**
  1. The Li & Yang review (Natl. Sci. Rev. 3, 365 (2016)) states that "the A2CrRuO6 are HSCs while A2CrOsO6 are BMSs". HSC means half semiconductor, with both edges in one spin channel. Li et al. 2015 therefore already proposed the unipolar character for A = Ca, Sr and Ba. Status: the quote comes from a screen agent's read of the article page; a direct PDF download returned 403 here. This supersedes the "not verified" entry in the prior-art table above.
  2. Williams et al., PRB 73, 104409 (2006): SrRu1−xCrxO3 made at up to 10.5 GPa shows "no Cr/Ru order at any x" (abstract). High pressure alone does not order Sr–Cr–Ru perovskites, which lowers the odds of ordered synthesis.
- **Ca2CrRuO6 in P21/n (`ca2crruo6/`, done 2026-12-30):**
  - Start: a 20-atom a⁻a⁻b⁺ cell built from the ordered cubic structure (`build.py`; spglib gives P2_1/c, i.e. P21/n). pw.x finds 4 symmetry operations.
  - Protocol, chosen to match the Sr2CrRuO6 reference:
    - PBE+U vc-relax at U = 3 / 1.5 eV;
    - at that geometry, band edges with PBE+U (U = 3 / 1.5), PBE+U with the Sr2CrRuO6 linear-response U (5.11 / 3.99) and HSE06 (NC, k = 2, nq = 2×2×1);
    - Sr2CrRuO6 at its PBE+U geometry gives W = −0.18, −0.11 and +0.32 eV for the same three methods.
  - New pseudopotentials: Ca.pbe-spn-kjpaw_psl.1.0.0 (pslibrary `paw_ps_high.job`, ld1.x) and PseudoDojo v0.4 Ca-sp (ONCVPSP, UPF output). Like the other pseudopotentials, they live in the linked `runs/pp` and `rhombo/pp_nc` directories, outside git.
  - Relaxed cell (PBE+U, 19 BFGS steps, P = 0.02 kbar): a = 5.502, b = 5.374, c = 7.662 Å; Cr–O 1.99–2.00 Å, Ru–O 1.97 Å; Cr–O–Ru 151.0–151.8° (Sr2CrRuO6: 180°). Net moment 0.00 μB.
  - Band edges at that geometry (W = hole window, > 0 means unipolar):

    | Method | Ca2CrRuO6 W (eV) | gap (eV) | Sr2CrRuO6 W (eV) |
    |---|---|---|---|
    | PBE+U 3 / 1.5 | −0.152 (bipolar) | 0.75 | −0.18 |
    | PBE+U 5.11 / 3.99 (Sr LR U, not recomputed for Ca) | −0.158 (bipolar) | 1.28 | −0.11 |
    | HSE06 | **+0.359 (unipolar)** | 1.85 | +0.32 |

  - HSE06 convergence: the first attempt with `-nbgrp 4` was OOM-killed at the EXX start (`hse_k2_oom_nbgrp4.out`); the rerun with plane-wave parallelization peaked at 4.3 GB. Stopped by hand after 7 EXX cycles at dexx = 3.6e-6 Ry, because W had settled: 0.421, 0.380, 0.365, 0.359 eV over cycles 4–7. (The energy analyze.py prints for this run is the initial PBE energy; the HSE energy is on the `!!` line.)
  - **Result: the strong a⁻a⁻b⁺ tilting does not resolve the method split.** Both Hubbard runs stay bipolar (W within 0.05 eV of Sr2CrRuO6); HSE06 stays unipolar with a slightly larger window. The question of which camp is right moves to the experimental benchmarks (`benchmarks/`, `cr2o3/`).
