# Vals.ai compensated-magnet ledger (YBaMnFeO5, KV[Cr(CN)6]) and AI-agent materials discovery: status as of 2026-12-19

Method note: researched 2026-12-19. The GitHub REST API was refused for this repo, but the repo was cloned read-only through git (full history, no code executed). The issue page was read through WebFetch. digg.com, arxiv.org, ncbi.nlm.nih.gov and cen.acs.org did not resolve in this sandbox, so claims from those sites come from search snippets only and are marked as such.

## Q1: What has happened to the YBaMnFeO5 / KV[Cr(CN)6] claims since ~Oct 4, 2026?

### Takeaway
No experiment found. Nobody has reported re-making KV[Cr(CN)6], attempting YBaMnFeO5, or measuring XMCD or spin-resolved photoemission on either compound, and no independent arXiv recomputation turned up. The repo has had no commits since Oct 4, 2026. The only follow-up found is one open, unanswered GitHub issue (Oct 11, 2026): an outside AI-assisted audit that flags two numerical problems in the published ledger.

### Cited Findings
**Original claims (primary sources)**
- Blog "Two Room-Temperature Antiferromagnetic Semiconductor Candidates", dated Oct 4, 2026. 90+ Claude Opus 5.5 agents worked for about 3 days. Vals' own caveat: "These are predictions for perfect crystals; nobody has measured the spin sorting yet. The next step is to make KV[Cr(CN)₆] again and measure it." — [Vals blog](https://vals.ai/blogs/room-temperature-magnetic-semiconductors); [Vals AI on X](https://x.com/ValsAI/status/2107204461374648618); [Vals AI on X, thread start](https://x.com/ValsAI/status/2107204457738256749)
- Secondary coverage: AlphaSignal, ai-tldr, aicoder.com (Oct 6), explainx, binaryverseai, GadgetReview ("Sitting in a 1999 Chemistry Journal for 27 Years"), Brian Roemmele's Substack ("undiscovered public knowledge" framing), and @kimmonismus on X. All repeat the blog's numbers. KV[Cr(CN)6] is quoted with a gap of about 2.1 eV and spin windows of 1.0 eV (holes) and 1.4 eV (electrons). — [AlphaSignal](https://alphasignal.ai/news/vals-ai-deploys-90-claude-agents-to-hunt-room-temperature-magnetic); [ai-tldr](https://ai-tldr.dev/releases/vals-ai-opus-5-5-magnetic-semiconductors/); [AICoder](https://aicoder.com/news/news-20261006-vals-opus-5-5-agents-room-temp-compensated-magnets); [GadgetReview](https://www.gadgetreview.com/sitting-in-a-1999-chemistry-journal-for-27-years-ai-agents-just-flagged-a-spintronic-semiconductor); [Roemmele Substack](https://brianroemmele.substack.com/p/ai-in-undiscovered-public-knowledge); [kimmonismus on X](https://x.com/kimmonismus/status/2107395696265494665)
- Hacker News: one write-up reportedly cites "200+ points". The HN thread itself was not found, so commenter content is unknown. — search snippet via [explainx](https://www.explainx.ai/blog/opus-5-5-agents-room-temperature-magnetic-semiconductor-candidates-2026) / [binaryverseai](https://binaryverseai.com/room-temperature-semiconductor-claude-opus-5-5/)

**Repo commit history: verified from the git clone**
- All 11 commits are dated 2026-10-04 (13:18 to 19:35, UTC-7, author spicylemonade). The HEAD of `main` is 45551de, which matches `git ls-remote`, so there have been **no commits since Oct 4, 2026**. — [commits](https://github.com/spicylemonade/compensated-magnet-ledger/commits)
- On launch day the ledger made several corrections and narrowings to its own claims:
  - 6602043 "Address an outside review". It corrected the YBaMnFeO5 hull distance from +2.6 to **+13.7 meV/atom**: two competing phases (BaFe2O4, Ba6Y2Fe4O15) finished later and lowered the hull. It also states that 420 K (raw) and 490 K (calibrated) are two separate estimates. It notes that the 1999 sample is a hydrated powder with 0.125 μB/f.u. and orders at 365 K after heating, and that its gap and spin windows have never been measured. It adds that the zero net moment is exact only for an ideal collinear crystal at 0 K. — [commit 6602043](https://github.com/spicylemonade/compensated-magnet-ledger/commit/6602043)
  - 943979b and 071c13e. The agents' literature search **missed Middlemiss, Lawton & Wilson, J. Phys.: Condens. Matter 20, 335231 (2008)**. That paper's Fig. 3a (35% exact exchange, CRYSTAL03) already shows both band edges in the same spin channel, with windows of about 3.1 and 1.5 eV, though the paper does not remark on it. Its gap of 2.1 eV agrees with the ledger's 2.09 eV. The ledger therefore narrowed its novelty claim to "pointing out, quantifying and stress-testing" the effect, plus the Luttinger-compensated-magnet identification. — [commit 071c13e](https://github.com/spicylemonade/compensated-magnet-ledger/commit/071c13e); [LEDGER.md](https://github.com/spicylemonade/compensated-magnet-ledger/blob/main/LEDGER.md)
  - d7904fa. It adds two citations. Kabalan et al., Chem. Phys. 352, 85 (2008) ([arXiv:0802.3619](https://arxiv.org/pdf/0802.3619)) computed an insulating zero-moment state using LDA, but reported no spin of the band edges. Guo et al. ([arXiv:2502.18136](https://arxiv.org/pdf/2502.18136)) predicted the cyanide LCM semiconductors Mn(CN)2 and Co(CN)2, with T_N of 210 K and 75 K and "bipolarized" (opposite-spin) band edges, and called for room-temperature LCMs. — [commit d7904fa](https://github.com/spicylemonade/compensated-magnet-ledger/commit/d7904fa)
  - 45551de. A converged HSE06 run of the dihydrate gives a gap of 2.14 eV, a hole window of 2.31 eV (previously 2.43) and an electron window of 1.40 eV (previously 1.42). Both edges remain in one spin channel. — [commit 45551de](https://github.com/spicylemonade/compensated-magnet-ledger/commit/45551de)
- The README records the agents' own adversarial grading. YBaMnFeO5 is a "design study, not a realizable discovery". KV[Cr(CN)6] is "solid 'identification plus numbers', not a breakthrough". — [README](https://github.com/spicylemonade/compensated-magnet-ledger)

**Post-launch critique: GitHub issue #1 (the only issue; open; no comments or maintainer reply as of 2026-12-19)**
- Issue #1, "Independent audit: YBaCuFeO5 benchmark and antisite 'gaps' still use provisional or threshold-artefact values", opened **Oct 11, 2026 by FedeCuci**. The author says the audit was AI-generated ("Please check before acting"). Its claims:
  - The YBaCuFeO5 benchmark (Y27, caveat 13) used 55 of the 90 finished runs. Refitting on all 90 gives T_order ≈ 1360 K instead of 1120 K, and the short-range-order (η) analysis puts it near 1400 K instead of 1150 K. This **strengthens** the negative verdict on making YBaMnFeO5, but it weakens the calibration claim (the 1150 K freeze-out and the 1210 K variant reaching the synthesis window).
  - The antisite "gaps" Y19/Y20 (0.010 and 0.300 eV) look like artefacts of an occupation >0.5 rule. The opposite-spin channel is metallic, with fractional spin-down occupations of 0.13 to 0.60 at E_F.
  - Smaller points: the YBaMnFeO5 cluster expansion was fit to provisional data (still ≈915 K, but the error model is too narrow). The exchange fit is rank-deficient (rank 9 of 11). T_N = 414 ± 4 K uses the same seeds throughout; other seeds give 402 to 421 K.
  — [Issue #1](https://github.com/spicylemonade/compensated-magnet-ledger/issues/1)

**Synthesis or measurement attempts**
- None found. Searches for KV[Cr(CN)6] together with spin-resolved photoemission, XMCD, re-synthesis, or Luttinger compensation returned only the ledger, its coverage and the 2008 papers. — [search results incl. ledger](https://github.com/spicylemonade/compensated-magnet-ledger/blob/main/BLOG.md)
- Related but separate Prussian-blue magnetism work: arXiv:2611.02820 (Nov 2026), "Magnetic order in Co[Cr(CN)6]2/3·zH2O and its interplay with correlated vacancy order", uses neutron powder diffraction and Monte Carlo. The full text could not be fetched. Snippets show no mention of KV[Cr(CN)6] or the Vals work, but it is relevant to the ledger's own caveat that vacancies and hydration control real samples. — [arXiv:2611.02820](https://arxiv.org/pdf/2611.02820)

### Inferences
- The predictions stand as unrefuted and untested. Ten weeks of silence (no commits, no maintainer response to issue #1) suggests the ledger is a one-time release rather than an ongoing project.
- Issue #1 makes the "Mn/Fe order scrambles ~950 K, hard to synthesize" conclusion for YBaMnFeO5 more pessimistic, not less. The headline T_N of about 420 K is only mildly affected (about ±10 K from seed variance).
- The main KV[Cr(CN)6] claim (same-spin band edges) has, in effect, been independently corroborated by older work. Middlemiss 2008 shows the same feature with a different code and basis set. What remains novel is the LCM framing and the quantified spin windows, not the band structure itself.

### Gaps
- The Hacker News thread and its comments were not found. digg.com was blocked.
- Whether issue #1 was answered privately, or whether Vals posted a blog update, is unknown: vals.ai was not fetched directly, only its search snippets.
- No arXiv preprint by Vals or by independent groups on these compounds was found. arXiv could not be browsed directly to confirm.
- Comment from named physicists on social media was not found.

## Q2: State of Luttinger-compensated magnets and altermagnets research (2025–2026)

### Takeaway
The LCM and "fully compensated ferrimagnet" literature remains almost entirely computational: DFT predictions, high-throughput screens and model proposals. No experiment measuring spin-split bands in an LCM was found. Altermagnetism has advanced further experimentally, with spin-resolved ARPES confirmations, though the 2026 example found was at low temperature.

### Cited Findings
- Guo et al. 2025 predicted Mn(CN)2 and Co(CN)2 as Luttinger-compensated bipolarized magnetic semiconductors, below room temperature. — [arXiv:2502.18136](https://arxiv.org/pdf/2502.18136)
- "Data-Driven Discovery of Unconventional Antiferromagnets" (Cui et al., arXiv:2606.00409, Advanced Science 2026) screened Materials Project entries. It reports 36 altermagnets and 11 Luttinger-compensated ferrimagnets, of which 22 altermagnets and 9 LCFs are newly reported. The work is computational. — [arXiv:2606.00409](https://arxiv.org/html/2606.00409v1); [Adv. Sci.](https://advanced.onlinelibrary.wiley.com/doi/full/10.1002/advs.76844)
- Other theory: "Fully Compensated Lines in Ferrimagnets" (DFT, about 1 eV non-relativistic splitting in GdCo5-type systems) — [arXiv:2601.22857](https://arxiv.org/pdf/2601.22857). "Hidden fully-compensated ferrimagnetism" proposes a spin-ARPES test — [arXiv:2507.11118](https://arxiv.org/html/2507.11118). Electric-field-tunable LCM in CrCl2 chains — [arXiv:2510.22153](https://arxiv.org/pdf/2510.22153). Coexisting altermagnetic and compensated-ferrimagnetic motifs in a multiferroic (Oct 2026) — [arXiv:2610.21770](https://arxiv.org/pdf/2610.21770).
- Altermagnet experiment, 2026: Nature Communications reports spin-resolved ARPES observation of g-wave altermagnetic spin splitting in an intercalated TMD, measured at 7 K. — [Nat. Commun. s41467-026-76784-x](https://www.nature.com/articles/s41467-026-76784-x)
- Theory on RFeO3 magnon splitting notes that a magnon spin-splitting Nernst effect has been observed experimentally in LuFeO3 films. — [npj Comput. Mater. 2026](https://www.nature.com/articles/s41524-026-02129-3)
- Candidate room-temperature metal-to-insulator transition in the altermagnet CsCr2S2O (arXiv, Apr 2026). — [arXiv:2604.02114](https://arxiv.org/pdf/2604.02114)

### Inferences
- The field consensus, also stated in the ledger, is that a room-temperature, semiconducting, experimentally verified LCM does not yet exist. That is why the KV[Cr(CN)6] claim got attention, and also why it needs experimental verification.

### Gaps
- No primary source was retrieved for the 2025 Nature Physics room-temperature metallic d-wave altermagnet papers that the search mentioned (e.g., KV2Se2O / Rb1-δV2Te2O-type layered compounds). The names come from background knowledge and are unverified here.
- No experimental LCM band-structure measurement was found. This is a search result, not proof that none exists.

## Q3: Other AI/agent-driven materials discovery efforts (2025–2026) and lessons

### Takeaway
Autonomous labs and AI scientists reported more results in 2026, notably Lila's 2,942-catalyst OER campaign. The recurring lesson since the A-Lab and GNoME critiques is that "new to the database" does not mean "new to science", and that characterization quality and literature coverage are the weak points. The Vals ledger's missed Middlemiss 2008 paper is another instance of the same failure mode.

### Cited Findings
- **A-Lab (Nature 2023) correction:** Nature published an Author Correction (January 2026 per secondary sources). It says "novel" meant new to the prediction platform, not necessarily new to science, and revises the count to 36 of 57 targets (from 41 of 58). Based on search snippets; the primary page was not fetchable. — [PMC Author Correction](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12872444/)
- Earlier critiques: Palgrave, Leeman and colleagues (XRD/Rietveld quality; existing materials claimed as new), and Cheetham & Seshadri on GNoME's structures. Summarized by secondary sources only. — [pdpspectra blog](https://pdpspectra.com/blog/ai-materials-discovery-gnome-2026/); [Pebblous report](https://blog.pebblous.ai/report/ai-reshaping-scientific-discovery/en/)
- MatterGen: a blog claims a 2026 Materials Horizons analysis found that many of MatterGen's "novel" outputs were already in its training set. **Unverified**: the claim appears in one blog only. — [pdpspectra blog](https://pdpspectra.com/blog/ai-materials-discovery-gnome-2026/)
- **Lila Sciences:** Around Sept 25, 2026, its autonomous lab proposed, synthesized and screened 2,942 oxide catalysts (53 systems, 26 elements) for acidic OER and found six Pd-based oxide families as Ir/Ru-free candidates. It is a preprint, and C&EN notes that durability in real electrolyzers is unproven. On Dec 1, 2026, Amazon announced "Discovery Labs" with up to $100M for a materials partnership with Lila. — [C&EN (snippet)](https://cen.acs.org/business/start-ups/lila-ai-hydrogen-catalyst-electrolyzer/104/web/2026/10); [postcutoff summary](https://postcutoff.com/e/2026-09-25-lila-ai-lab-palladium-oer-catalysts/); [CASRAI](https://casrai.org/news/amazon-discovery-labs-lila-materials-research-100-million-2026)
- **Periodic Labs:** It has published little validated discovery so far. It introduced "Periodic Neon", a trillion-parameter science model, in Sept 2026 (secondary sources). — [MIT Tech Review, Dec 2025](https://www.technologyreview.com/2025/12/15/1129210/ai-materials-science-discovery-startups-investment/); [newmarketpitch](https://newmarketpitch.com/blogs/news/ai-materials-discovery-top-startups)
- **FutureHouse / Edison Scientific (Kosmos):** Kosmos was announced as an "AI Scientist". Its one materials-science "discovery" reproduced a finding from a post-training-cutoff preprint rather than producing a new validated material. The company self-reports 79.4% of conclusions as accurate. A $70M seed round was reported, with conflicting dates (Dec 2025 vs Dec 2026). — [Edison: Kosmos](https://edisonscientific.com/news/announcing-kosmos); [WOWTALE Dec 18, 2026](https://en.wowtale.net/2026/12/18/236550/)
- Survey context: "Embodied AI for Scientific Discovery" (arXiv, Nov 2026). — [arXiv:2611.04371](https://arxiv.org/pdf/2611.04371)

### Inferences
- The Vals project's open-ledger approach handled the known failure modes better than most efforts: it published raw outputs, pre-registered pass/fail criteria, corrected itself publicly and narrowed its novelty claim within hours. It still repeated the most common failure (incomplete literature search) and, like nearly every computational-only effort, it has not crossed into experiment.
- Across 2026 efforts, the pattern is that agents produce candidates and computations quickly, while synthesis and characterization are the bottleneck. That is the gap the Lila/Amazon and Periodic investments target.

### Gaps
- No primary source was obtained for GNoME follow-up results in 2026, MatterGen's experimental validation status, or A-Lab's latest output. arXiv, NCBI and C&EN were blocked in this sandbox.
- Funding figures for Lila and Periodic conflict across low-quality aggregators and are omitted.
