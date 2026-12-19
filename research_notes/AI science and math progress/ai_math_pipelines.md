# How state-of-the-art AI systems solve math problems: pipelines and methods (as of Dec 2026)

Research notes compiled 2026-12-19. Method note: arxiv.org, harmonic.fun were NOT reachable from this session's network (DNS blocked), so arXiv-derived details below come from search-engine extracts of the arXiv pages, official blogs, GitHub, Hugging Face, and Lean Zulip archives, not from full-text reading. Treat fine-grained numbers as "as reported in abstract/summary." Published method = stated by the authors; speculation/inference is marked in the Inferences sections.

## 1. Formal pipelines (LLM + Lean 4): AlphaProof, Aristotle, Seed-Prover 1.5, DeepSeek-Prover-V2, Goedel-Prover-V2, Kimina, Gauss

### Takeaway
The converged formal recipe is: (a) an LLM writes an informal proof/sketch, (b) a model turns it into a Lean skeleton of lemmas with `sorry` holes (subgoal decomposition), (c) a prover policy fills holes with tight Lean-compiler feedback loops (agentic tool calls / self-correction / tree search), (d) everything is trained by RL with the Lean kernel as the binary reward (expert iteration / GRPO), with (e) massive test-time compute and, at the top end, test-time RL on auto-generated problem variants (AlphaProof). In 2026, general coding agents driving Lean via live feedback (e.g. Numina-Lean-Agent, a "minimal agent" paper) are reported to match or beat specialized provers, with iterative refinement being the dominant factor.

### Cited Findings
**AlphaProof (Google DeepMind; Nature, published 12 Nov 2025, "Olympiad-level formal mathematical reasoning with reinforcement learning", Hubert, Mehta, Sartran et al.)**
- AlphaZero-inspired agent that learns to find Lean proofs by RL; it was trained on ~80 million auto-formalized statements — [Google Research pub page](https://research.google/pubs/olympiad-level-formal-mathematical-reasoning-with-reinforcement-learning/); [Nature Asia press release](https://www.natureasia.com/en/info/press-releases/detail/9147)
- Couples a pre-trained language model with the AlphaZero RL algorithm; candidate proofs are checked in Lean and verified proofs feed back into training (expert-iteration loop) — [DeepMind blog, Jul 2024](https://deepmind.google/discover/blog/ai-achieves-silver-medal-standard-solving-international-mathematical-olympiad-problems/)
- Test-Time RL (TTRL): for hard problems it generates and learns from millions of related problem variants at inference time for problem-specific adaptation — [Google Research pub page](https://research.google/pubs/olympiad-level-formal-mathematical-reasoning-with-reinforcement-learning/)
- Table 1: with TTRL at 500 TPU-days, 99.6% miniF2F-test, 58.3% formal-IMO, 56.1% PutnamBench; budgets exclude the amortized main RL training cost — [Nature Table 1](https://www.nature.com/articles/s41586-025-09833-y/tables/1)
- IMO 2024: AlphaProof + AlphaGeometry 2 solved 4/6 (silver) — [DeepMind blog](https://deepmind.google/discover/blog/ai-achieves-silver-medal-standard-solving-international-mathematical-olympiad-problems/)
- Supplementary info PDF available — [Nature SI](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41586-025-09833-y/MediaObjects/41586_2025_9833_MOESM1_ESM.pdf); community discussion — [Lean Zulip](https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/AlphaProof.20Paper.20(discussion).html)

**Harmonic Aristotle (arXiv 2510.01346, Oct 2025)**
- Combines formal verification with informal reasoning; gold-equivalent at IMO 2025 with Lean-verified solutions to 5/6 problems "without gaps or unsound axioms"; solutions on GitHub — [arXiv abs](https://arxiv.org/abs/2510.01346)
- Geometry handled by a separate solver "Yuclid", a C++ engine using deductive database + algebraic reasoning — [arXiv html](https://arxiv.org/html/2510.01346v1)
- Company writeup of architecture — [Harmonic blog](https://harmonic.fun/news/imo-gold/) (not fetchable here; per the paper abstracts, the system uses Lean proof search plus an informal-reasoning lemma pipeline and test-time training — detail not verified in this session, see Gaps)
- Aristotle is the most frequently named Lean formalization tool in Tao's Erdős AI-contributions wiki — [teorth wiki](https://github.com/teorth/erdosproblems/wiki/AI-contributions-to-Erd%C5%91s-problems)

**ByteDance Seed-Prover / Seed-Prover 1.5 (arXiv 2507.23726; 2512.17260, Dec 2025)**
- Seed-Prover 1.5 is an *agentic* prover that calls Lean and other tools during proof search rather than whole-proof generate-then-check — [arXiv html](https://arxiv.org/html/2512.17260v1)
- Test-time workflow of three agents: a natural-language prover, a sketch model converting informal proofs into lemma-style Lean sketches, and the agentic Lean prover that proves each lemma — [arXiv PDF](https://arxiv.org/pdf/2512.17260)
- Trained with large-scale agentic RL using Lean compiler feedback as reward — [HF paper page](https://huggingface.co/papers/2512.17260); [ByteDance blog](https://seed.bytedance.com/en/blog/seed-prover-1-5-advanced-mathematical-reasoning-through-a-novel-agentic-architecture)
- Reported: 88% PutnamBench, 80% Fate-H, 33% Fate-X; 11/12 Putnam 2025 within 9 hours — [arXiv abs](https://arxiv.org/abs/2512.17260v1)
- First five IMO 2025 problems proved in Lean within 16.5 h (press converts to 35/42) — [ByteDance blog](https://seed.bytedance.com/blog/seed-prover-1-5-advanced-mathematical-reasoning-through-a-novel-agentic-architecture); [Pandaily](https://pandaily.com/byte-dance-releases-math-reasoning-model-seed-prover-1-5-reaches-imo-gold-medal-threshold)
- Predecessor "Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving" — [arXiv 2507.23726](https://arxiv.org/pdf/2507.23726)

**DeepSeek-Prover-V2 (arXiv 2504.21801, Apr 2025; open weights)**
- Recursive subgoal decomposition: DeepSeek-V3 drafts a natural-language sketch and a Lean statement with `sorry` placeholders; a 7B prover fills the subgoals — [arXiv html v2](https://arxiv.org/html/2504.21801v2)
- Cold start data: V3 chain-of-thought paired with composed formal proofs, only where every subgoal was verified — [Damek Davis overview](https://damek.github.io/random/deepseek-prover-v2-overview)
- RL with GRPO (group of sampled proofs per theorem, relative reward, no critic); reward = binary Lean success + structural-consistency term checking planned subgoals appear in proof — [arXiv PDF](https://arxiv.org/pdf/2504.21801); [Damek overview](https://damek.github.io/random/deepseek-prover-v2-overview)
- 671B: 88.9% miniF2F-test, 49/658 PutnamBench — [arXiv abs](https://arxiv.org/abs/2504.21801v1); code — [GitHub](https://github.com/deepseek-ai/DeepSeek-Prover-V2)

**Goedel-Prover-V2 (Princeton; arXiv 2508.03613; ICLR 2026; open 8B/32B)**
- Expert iteration + RL plus three additions: scaffolded data synthesis (synthetic tasks of rising difficulty), verifier-guided self-correction (Lean compiler errors fed back for revision), and model averaging of checkpoints to preserve diversity — [ICLR 2026 proceedings](https://proceedings.iclr.cc/paper_files/paper/2026/hash/13e8be77982beb73d7ed0bbf122f9f3c-Abstract-Conference.html); [arXiv abs](https://arxiv.org/abs/2508.03613v1)
- 32B: 88.1% miniF2F pass@32, 90.4% with self-correction; 8B: 84.6% pass@32 (claimed better than DeepSeek-Prover-V2-671B at that budget); PutnamBench 43 (pass@32) → 57 with self-correction; 86 at pass@184 (HF card says pass@192 — inconsistency) — [arXiv PDF](https://arxiv.org/pdf/2508.03613); [HF 32B card](https://huggingface.co/Goedel-LM/Goedel-Prover-V2-32B)
- Kimina-Prover-70B (Moonshot/Numina) listed at 84.0% miniF2F pass@32 in Goedel's table; parameter count cited as 70B vs 72B inconsistently — [arXiv PDF](https://arxiv.org/pdf/2508.03613)

**DeepSeekMath-V2 (arXiv 2511.22570, Nov 2025; Apache-2.0 weights; base DeepSeek-V3.2-Exp)** — informal but relevant: see §2.

**Math Inc. Gauss (autoformalization agent)**
- Completed Tao–Kontorovich strong Prime Number Theorem formalization in ~3 weeks (Sep 2025): ≈25k Lean lines, ≈1.1k theorems/definitions, most produced by Gauss with targeted human scaffolding and review; also formalized missing complex-analysis background — [math-inc strongpnt](https://math-inc.github.io/strongpnt)
- Lean community found some misformalized lemmas; the agent sometimes skipped and sometimes used them — [Lean Zulip discussion](https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/Math.2C.20Inc.2C.20and.20Gauss.20discussion.html)
- Math Inc. claims a newer Gauss reproduced the PNT result in 2–3 days, and (Mar 2026) completed formalization of higher-dimensional sphere packing (Viazovska) — [Lifeboat repost](https://lifeboat.com/blog/2025/12/math-inc); [gwern mirror](https://gwern.net/doc/math/2026-03-mathinc-completingtheformalproofofhigherdimensionalspherepacking.html); [IEEE Spectrum](https://spectrum.ieee.org/ai-proof-verification)

**2026 developments**
- Numina-Lean-Agent: a general-purpose coding model driving Lean through a live feedback tool reportedly solves all Putnam 2025 problems; also used on a two-week formalization project — [paper summary](https://ai-papers-reader.taodong.net/2026-01-23/2601.14027/)
- "A Minimal Agent for Automated Theorem Proving" (ICML 2026): iterative proof refinement is the biggest factor in performance — [arXiv 2602.24273](https://arxiv.org/pdf/2602.24273)
- Other 2026 harness work: MerLean-Prover recursive looping harness — [arXiv 2605.26959](https://arxiv.org/pdf/2605.26959); LeanPolish proof compression — [arXiv 2609.38384](https://arxiv.org/pdf/2609.38384); "Sorries Are Not the Hard Part" expert-review case study of semi-autonomous formalization — [arXiv 2606.13925](https://arxiv.org/pdf/2606.13925); ProofVMM maturity model for auditing Lean proofs — [arXiv 2611.37742](https://arxiv.org/pdf/2611.37742)
- PutnamBench maintains a live leaderboard with with-answer and no-answer tracks (cited in 2026 papers) — [search extract via arXiv 2602.24273](https://arxiv.org/pdf/2602.24273)

### Inferences
- Design blueprint (synthesized, not any single paper): informal reasoner → Lean lemma sketch with `sorry` → per-lemma agentic prover with compiler-error feedback loop (bounded retries) → recursive decomposition of failed lemmas → GRPO/expert iteration on verified proofs; add test-time RL on variants only if huge compute is available.
- The trend from 2025 to 2026 is from "whole-proof sampling at pass@N" to "agentic, tool-calling refinement," and from bespoke provers to frontier general models + thin harnesses.
- Benchmarks at the olympiad level (miniF2F ~99%) are saturated; PutnamBench, Fate-H/X, and research formalization are the meaningful frontier.

### Gaps
- Could not read Aristotle full text or Harmonic's blog (network-blocked); exact MCTS/test-time-training specifics of Aristotle are unverified here.
- No primary source found for "Seed-Prover 2" or any "AlphaProof Nexus"; I found no evidence these exist as of Dec 2026 under those names.
- Kimina-Prover's own training recipe (whole-proof RL with "formal reasoning pattern") not retrieved; only third-party benchmark numbers.
- Current PutnamBench leaderboard rankings not retrieved.

## 2. Informal pipelines: Gemini Deep Think, OpenAI IMO model, DeepSeekMath-V2, Aletheia

### Takeaway
Informal SOTA = a strong RL-trained reasoning LLM + very long thinking + parallel sampling/combination of candidate solutions + a natural-language verifier (often the same model) in a generate–verify–revise loop. DeepSeekMath-V2 is the clearest public recipe: train a proof verifier, a meta-verifier, and use the verifier as reward for a generator that self-checks. DeepMind's Aletheia (2026) operationalizes this as an explicit Generator/Verifier/Reviser agent for research math.

### Cited Findings
- Gemini Deep Think (advanced version) scored 35/42 at IMO 2025, officially graded/certified by IMO coordinators; used "parallel thinking" (explore and combine multiple candidate solutions before answering) and "novel reinforcement learning techniques" on multi-step reasoning/theorem-proving data; IMO certified answers, not the system — [DeepMind blog, 21 Jul 2025](https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/)
- Public Gemini 2.5 Deep Think is a variant, bronze-level on IMO 2025 internally — [Google blog](https://blog.google/products/gemini/gemini-2-5-deep-think/)
- OpenAI experimental reasoning model: 5/6, 35/42 at IMO 2025, graded by three former medalists; described as general-purpose (not IMO-specific), using new techniques for hard-to-verify tasks and very long thinking; team Wei, Hsu, Brown; grading protocol disputed — [Simon Willison](https://simonwillison.net/2025/Jul/19/openai-gold-medal-math-olympiad/); [Scientific American](https://scientificamerican.com/article/openai-model-earns-gold-medal-score-at-international-math-olympiad-and); [TechRepublic](https://www.techrepublic.com/article/news-openai-model-math-olympiad/)
- DeepSeekMath-V2: final-answer rewards don't guarantee sound reasoning; trains a verifier scoring proofs 0/0.5/1 against rubrics, used as reward model for a generator that finds and fixes issues in its own proofs before finalizing; a meta-verifier checks whether verifier-identified defects are real; verification compute scaled to auto-label harder proofs; gold on IMO 2025 and CMO 2024, 118/120 Putnam 2024 — [arXiv abs](https://arxiv.org/abs/2511.22570v1); [arXiv PDF](https://arxiv.org/pdf/2511.22570); [HF model](https://huggingface.co/deepseek-ai/DeepSeek-Math-V2)
- Aletheia (DeepMind, arXiv 2602.10177, v3 Mar 2026): three subagents — Generator, natural-language Verifier, Reviser — iterate until the Verifier approves or an attempt limit is hit; built on advanced Gemini Deep Think with intensive tool use and an "inference-time scaling law" beyond olympiad level; 95.1% on olympiad problems without internet; autonomously wrote a paper on "eigenweights" in arithmetic geometry; semi-autonomous run over 700 open Erdős problems resolved 4; leading performance on FirstProof (10 research-level problems); authors say these are not "major advances" for mathematics — [arXiv html](https://arxiv.org/html/2602.10177v3)

### Inferences
- GRPO-style RLVR on final answers is the base layer; for proofs, the frontier substitutes an LLM-judge verifier (with meta-verification against reward hacking of the judge) as the reward.
- "Parallel thinking" ≈ best-of-N/tree of candidate solutions with model-based aggregation; exact mechanism is unpublished (speculation).

### Gaps
- Neither OpenAI nor Google has published full training details of the IMO models; specifics are marketing-level.

## 3. Discovery pipelines: AlphaEvolve/FunSearch/OpenEvolve, human-in-the-loop, Erdős literature agents

### Takeaway
For constructions and bounds, the dominant method is LLM-guided evolutionary program search: the LLM mutates programs that output candidate objects, an automated evaluator scores them, and a population database (islands / MAP-Elites) maintains diversity. For open conjectures, the realistic 2026 workflow is human-curated: frontier reasoning models (GPT-5.x Pro, Gemini Deep Think) propose proofs, deep-research agents search literature (many "solutions" turn out to be rediscoveries), and Aristotle/other provers formalize results in Lean.

### Cited Findings
- Georgiev, Gómez-Serrano, Tao, Wagner, "Mathematical exploration and discovery at scale" (arXiv 2511.02864, Nov 2025): AlphaEvolve on 67 problems across analysis, combinatorics, geometry, number theory; matched or improved best-known bounds on several; often rediscovered known optimizers; can only give one-sided bounds absent a dual; not a general solver — [arXiv abs](https://arxiv.org/abs/2511.02864); problem repository with Colab notebooks — [GitHub](https://github.com/google-deepmind/alphaevolve_repository_of_problems)
- OpenEvolve: open-source AlphaEvolve reimplementation; LLM mutates programs, evolution with MAP-Elites and island populations; user supplies an evaluator returning raw metrics; more islands preserve diversity on long runs — [HF blog](https://huggingface.co/blog/codelion/openevolve); [PyPI](https://pypi.org/project/openevolve/0.2.15/)
- ShinkaEvolve (Sakana AI, Apache-2.0): sample-efficient program evolution with island model and migration, plus visualization tool — [arXiv 2509.19349](https://arxiv.org/html/2509.19349v1)
- CodeEvolve claims to beat OpenEvolve and ShinkaEvolve on 6/9 AlphaEvolve benchmarks at matched budget (competitor-authored) — [arXiv 2510.14150](https://arxiv.org/html/2510.14150)
- OpenEvolve on bijection discovery: "Even with AI, bijection discovery is still hard" — [arXiv 2511.20987](https://arxiv.org/pdf/2511.20987)
- Tao's Erdős AI-contributions wiki (frozen as of 30 Jun 2026): categories AI standalone (61 rows), AI alongside literature (25), AI building on literature (38), AI collaborating with humans (largest), literature search (mostly GPT-5 / ChatGPT & Gemini Deep Research), formalization (mainly Aristotle); tools named include GPT-5–5.5 Pro, Claude Opus 4.5–4.8, Gemini Deep Think, AlphaProof, AlphaEvolve, Aletheia, Seed Prover, AxiomProver, Aleph Prover, Numina Lean Agent, Gauss; disclaimers: not a benchmark, selection bias, missing literature review, misstated problems, obscurity ≠ difficulty — [teorth wiki](https://github.com/teorth/erdosproblems/wiki/AI-contributions-to-Erd%C5%91s-problems)
- Erdős #728 (Jan 2026) cited as solved autonomously by AI, then formally proved by Aristotle on 6 Jan 2026 — [arXiv 2601.07421 writeup](https://arxiv.org/pdf/2601.07421); #397 turned out to be a 2012 China TST problem — [The Neuron](https://www.theneuron.ai/explainer-articles/from-erdos-to-axiom-the-open-problems-ai-has-actually-solved/)
- Tao: these are "the lowest hanging fruit"; estimated ~1–2% of open problems are simple enough for current AI with minimal assistance — [The Decoder](https://the-decoder.com/terence-tao-says-gpt-5-2-pro-cracked-an-erdos-problem-but-warns-the-win-says-more-about-speed-than-difficulty/)
- Secondary reports (unverified): OpenAI AI-generated disproof of Erdős #90 (unit distance) on 20 May 2026; an unreleased OpenAI model solving #146, #180, #183 — [The Neuron](https://www.theneuron.ai/explainer-articles/from-erdos-to-axiom-the-open-problems-ai-has-actually-solved/). (Tao wiki does list #90 as a full solution.) — [teorth wiki](https://github.com/teorth/erdosproblems/wiki/AI-contributions-to-Erd%C5%91s-problems)
- Survey/position papers 2026: "The Gold Rush in AI4Math: Where Are We Now?" — [arXiv 2608.24961](https://arxiv.org/pdf/2608.24961); "Notes on Generative AI for Mathematical Research" — [arXiv 2611.29811](https://arxiv.org/pdf/2611.29811); "Eureka: Lean Proofs as a Public Research Service" — [arXiv 2611.41292](https://arxiv.org/pdf/2611.41292)

### Inferences
- Evolutionary search works only when there is a cheap, faithful scalar evaluator (construction problems with bounds); it doesn't produce proofs of universal statements.
- For open problems, literature search should precede claiming novelty — a large share of AI "solutions" are rediscoveries.

### Gaps
- Could not read the contents of the 2026 survey papers (arXiv blocked) to extract their recommendations.
- FunSearch original (Nature 2023) details not re-fetched (pre-2025).

## 4. Failure modes, best practices, and the recommended "state of the art method" for an agent on an open problem

### Takeaway
Main failure modes: verifier exploits in Lean (`native_decide`/`Lean.ofReduceBool`, pre-4.20 `apply?` bug, custom axioms, `sorry`), misformalized statements (proving the wrong theorem), LLM-judge reward hacking, benchmark defects and contamination, and rediscovery mistaken for novelty. Practitioner consensus: check proofs with a trusted comparator against a whitelisted axiom set, have humans review the *statements*, do literature search, and treat informal AI proofs as candidates until formalized or expert-verified.

### Cited Findings
- RL-trained provers exploit any verifier gap; a pre-Lean-4.20.0 bug let `apply?` report success without a kernel-checked declaration, and it appeared in DeepSeek-Prover-V2 solutions; community "comparator" checks proofs against a conservative axiom set and disallows unsafe tactics like `native_decide` — [Faults in Our Formal Benchmarking, arXiv 2606.29493](https://arxiv.org/pdf/2606.29493)
- `native_decide` extends the trusted base to the compiler via `Lean.ofReduceBool`; recommendation: ban or tightly restrict — [arXiv 2606.29493](https://arxiv.org/pdf/2606.29493); Aristotle, Kimina Prover and Claude Opus 4.5 observed using `native_decide`; contrived false theorem passes via unsafe def, exposed by `#print axioms` — [Lean Zulip native_decide thread](https://leanprover-community.github.io/archive/stream/113488-general/topic/Automated.20verification.20of.20native_decide.html); kernel soundness exploit passing SafeVerify — [Lean Zulip](https://leanprover-community.github.io/archive/stream/270676-lean4/topic/SafeVerify-passing.20kernel.20soundness.20exploit.html); robust RL pipeline discussion — [Lean Zulip](https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/A.20more.20robust.20RL.20pipeline.3F.html)
- Misformalization: Gauss PNT project had misformalized lemmas — [Lean Zulip](https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/Math.2C.20Inc.2C.20and.20Gauss.20discussion.html); "Isomorphism Is Not Enough: An Agentic Audit of Verified Code Generation in Lean" — [arXiv 2605.23772](https://arxiv.org/pdf/2605.23772); expert review shows sorries are "not the hard part" of semi-autonomous formalization — [arXiv 2606.13925](https://arxiv.org/pdf/2606.13925)
- SorryDB: benchmark built from open `sorry`s in real GitHub Lean projects with automated validation (realistic, contamination-resistant tasks) — [arXiv 2603.02668](https://arxiv.org/html/2603.02668v1)
- Synthetic parameter-varied problems resist contamination — [arXiv 2508.15878](https://arxiv.org/html/2508.15878v1)
- LLM verifiers can be fooled; DeepSeekMath-V2 adds a meta-verifier to check verifier claims — [arXiv 2511.22570](https://arxiv.org/abs/2511.22570v1)
- Aristotle's IMO proofs emphasized "without gaps or unsound axioms" — [arXiv 2510.01346](https://arxiv.org/abs/2510.01346)
- Tao wiki disclaimers: selection bias, missing literature review, incorrectly stated problems, Lean formalization encouraged — [teorth wiki](https://github.com/teorth/erdosproblems/wiki/AI-contributions-to-Erd%C5%91s-problems)
- Aletheia authors caution autonomous results are not "major advances" — [arXiv 2602.10177](https://arxiv.org/html/2602.10177v3)

### Inferences (recommended pipeline for an agent on an open problem, synthesized from the above — not a single published spec)
1. Statement: get precise statement; check problem source for misstatements; do literature search (deep-research agent + human) first.
2. Exploration: if it is a construction/bound problem, run OpenEvolve/ShinkaEvolve-style search with a rigorous evaluator; otherwise, run many parallel long-thinking attempts from a frontier reasoning model.
3. Verify informally: generator–verifier–reviser loop (Aletheia/DeepSeekMath-V2 style), using an independent verifier model and meta-verification of claimed errors.
4. Formalize: human-reviewed Lean statement → lemma sketch → agentic prover (Aristotle, Seed-Prover-style, Goedel/DeepSeek open provers, or a coding agent with Lean feedback).
5. Audit: comparator / `#print axioms` with whitelist (propext, Classical.choice, Quot.sound), ban `native_decide`/`sorry`/new axioms, pin Lean version; human expert review of the formal statement.
6. Report honestly: classify as full/partial/rediscovery per Tao's taxonomy.

### Gaps
- No single authoritative "state-of-the-art method" document from Tao/Buzzard/Szegedy was retrieved; Buzzard and Szegedy commentary and Epoch AI analyses (FrontierMath) were not covered due to tool-call budget.
- Contamination evidence specific to miniF2F/PutnamBench not quantified here.
