# Open-source repositories and frameworks that help AI agents do science (status as of 2026-12-19)

Method note: the GitHub API and plain `curl` to github.com were blocked in this session (HTTP 403 "GitHub access to this repository is not enabled"). Fetching GitHub pages with WebFetch did work, but only two were fetched. trishullab.github.io (PutnamBench leaderboard) and docs.materialsproject.org would not resolve, because they are outside this session's allowed network. Activity signals therefore come mostly from **PyPI's JSON API** (https://pypi.org/pypi/<pkg>/json), queried 2026-12-19, which gives the latest version, its upload date and the declared license. Most star counts could **not** be verified and are left out on purpose. No downloaded code was run.

## 1. Autonomous research agents (end-to-end "AI scientist" systems, literature agents, domain agents)

### Takeaway
Sakana's AI Scientist line is still the main open reference. v2 is template-free tree search; the new **v3 ("Agentic Scientist", Apache-2.0)** orchestrates off-the-shelf coding agents (Claude Code, Codex, Gemini CLI and others) instead of its own scaffolding. FutureHouse's open stack (PaperQA, Aviary, LDP) is still released often, though its frontier systems (Kosmos) are now commercial under the spinout Edison Scientific. Domain agents such as Biomni and ChemCrow get few releases, and ChemCrow looks stale.

### Cited Findings
- **AI-Scientist-v2** (https://github.com/SakanaAI/AI-Scientist-v2). About 7.6k stars and 1.0k forks; "AI Scientist Source Code License", which derives from the Responsible AI License, requires disclosure of AI use in any manuscript, and is not OSI-approved. It is end-to-end (hypothesis, experiments, analysis, manuscript), uses agentic tree search with no human templates, and produced a workshop paper accepted through peer review. Stated limitations: success rates lower than v1; runs LLM-written code, so needs a sandbox or Docker; Linux plus NVIDIA CUDA only; about $15–20 per experiment run plus about $5 for writing (Claude 3.5 Sonnet); Semantic Scholar rate limits weaken novelty checks. No GitHub releases. — [GitHub](https://github.com/SakanaAI/AI-Scientist-v2)
- **AI-Scientist-v3 / "The Agentic Scientist"** (https://github.com/SakanaAI/AI-Scientist-v3). About 890 stars, Apache-2.0, 94 commits, no releases. Starts from a `task.md`. Pipeline: task drafting → investigation → baselines/ablations → sealed final evaluation → post-hoc analysis → paper → optional review/revision. Drives `claude`, `codex`, `cursor`, `opencode`, `gemini` and `pi` through their headless CLIs, so one experiment can be repeated across agents. Limitations: agents run with full permissions ("--allow yolo") and inherit your API keys, so Docker is recommended; drafting from a bare brief is "experimental"; GPU presets refuse to run without matching GPUs; logs can leak document contents. — [GitHub](https://github.com/SakanaAI/AI-Scientist-v3)
- A development version of AI Scientist v3 reportedly produced a paper accepted at ALIFE 2026. — [aiweekly.co (aggregator)](https://aiweekly.co/alerts/sakana-ai-open-sources-agentic-scientist-v3-with-alife-2026-paper)
- **PaperQA (paper-qa)**, a FutureHouse RAG agent for scientific literature with citations. Apache-2.0; latest PyPI release **2026.8.12 (2026-08-12)**. — [PyPI](https://pypi.org/pypi/paper-qa/json); repo https://github.com/Future-House/paper-qa
- **Aviary (fhaviary)**, a gym framework for training language agents on scientific tasks. Apache-2.0; latest **0.37.0 (2026-09-15)**. **LDP** (language decision processes, the agent-training library paired with it): latest **1.12.1 (2026-12-14)**. — [PyPI fhaviary](https://pypi.org/pypi/fhaviary/json), [PyPI ldp](https://pypi.org/pypi/ldp/json); repos https://github.com/Future-House/aviary, https://github.com/Future-House/ldp
- Edison Scientific is FutureHouse's commercial spinout and the platform now sits under it. Kosmos (Edison's AI scientist, launched Nov 2025) is described as a major upgrade on Robin. Robin's code is open, but its hosted agent endpoints are closed. Some sources say PaperQA3 shipped in Feb 2026 as the engine of Edison's Literature agent; this is a secondary wiki claim and unverified. — [futurehouse.org/about](https://futurehouse.org/about), [Edison Labs: How we built Kosmos](https://labs.edisonscientific.com/research/how-we-built-kosmos/), [aiwiki (secondary)](https://aiwiki.ai/wiki/edison_scientific)
- The client SDKs moved: `futurehouse-client` was last released 0.7.1 on 2025-10-29, while `edison-client` is at **0.19.0 (2026-11-19)**, Apache-2.0. These are API clients for hosted (closed) agents, not open agents. — [PyPI futurehouse-client](https://pypi.org/pypi/futurehouse-client/json), [PyPI edison-client](https://pypi.org/pypi/edison-client/json)
- **Biomni** (Stanford SNAP), a general-purpose biomedical agent. Apache-2.0; latest PyPI **0.0.8 (2025-10-27)**, with no 2026 PyPI release seen. — [PyPI](https://pypi.org/pypi/biomni/json); repo https://github.com/snap-stanford/Biomni
- **ChemCrow**, an LLM chemistry agent with tool use. MIT; latest PyPI **0.3.24 (2024-03-27)**, which looks unmaintained. — [PyPI](https://pypi.org/pypi/chemcrow/json); repo https://github.com/ur-whitelab/chemcrow-public
- **data-to-paper** (Kishony lab), which steps from data to a paper with traceable outputs. MIT; latest **1.1.22 (2025-07-19)**. — [PyPI](https://pypi.org/pypi/data-to-paper/json)
- **GPT Researcher**, an open "deep research" agent. MIT; latest **0.17.0 (2026-11-09)**. — [PyPI](https://pypi.org/pypi/gpt-researcher/json); repo https://github.com/assafelovic/gpt-researcher
- **OpenAGS AutoScientist / auto-researcher** is MIT. It orchestrates agents across literature review, hypothesis, experiments, writing and review; latest release v0.0.6 (2026-04-24) per the search snippet, not checked on the repo page. — [GitHub](https://github.com/openags/AutoScientist)
- **Deep Researcher Agent** (arXiv 2604.05854) runs ML experiments continuously; it reports 30+ days of deployment across 4 projects. Code: github.com/Xiangyue-Zhang/auto-deep-researcher-24x7. — [arXiv](https://arxiv.org/pdf/2604.05854)
- **AI-Researcher** (HKUDS) is an autonomous scientific-innovation system. — [arXiv 2505.18705](https://arxiv.org/pdf/2505.18705)
- Other 2026 papers on agentic science frameworks: DiscoveryAgent (arXiv 2611.21950), a scientist-centric framework, and Copanion (arXiv 2612.04936), a "trustworthy autonomous research agent". — [DiscoveryAgent](https://arxiv.org/pdf/2611.21950), [Copanion](https://arxiv.org/pdf/2612.04936)

### Inferences
- In late 2026, the open AI-scientist design is moving away from bespoke agent loops toward **orchestrating general coding agents** (AI-Scientist-v3). For an agent like Claude Code, the practical move is to adopt v3's pipeline contract (task.md → sealed eval → paper) rather than v1/v2's custom scaffolding.
- For literature grounding, PaperQA (plus an arXiv MCP server) is still the most-maintained open choice. FutureHouse's newest capabilities sit behind hosted APIs.
- Domain agents from 2023–25 (ChemCrow, early Biomni, data-to-paper) are better read as reference designs than as maintained dependencies.

### Gaps
- Star counts and last-commit dates for most repos (GitHub API blocked); Agent Laboratory (https://github.com/SamuelSchmidgall/AgentLaboratory), SciAgents (lamm-mit/SciAgentsDiscovery) and Robin (Future-House/robin) were not checked for 2026 activity.
- No open-source "Google co-scientist" analogue was verified in this pass.
- Whether open-weight PaperQA3 exists, versus only the hosted version, is not confirmed.

## 2. Math agents and tooling (Lean 4, provers, evolutionary search)

### Takeaway
The open Lean agent stack is active: LeanInteract (Oct 2026 release) and lean-lsp-mcp (Nov 2026, the MCP bridge for agents such as Claude Code) are current, and OpenEvolve and ShinkaEvolve (open AlphaEvolve-style systems) both released in Nov 2026. LeanDojo's PyPI package has had no release since mid-2025. Among open-weight provers, Goedel-Prover-V2 (ICLR 2026) is the established baseline, and newer 2026 arXiv entries such as Pythagoras-Prover claim higher PutnamBench scores.

### Cited Findings
- **LeanInteract**, a Python interface to the Lean 4 REPL. MIT; latest **0.11.6 (2026-10-18)**. — [PyPI](https://pypi.org/pypi/lean-interact/json); repo https://github.com/augustepoiroux/LeanInteract
- **lean-lsp-mcp**, an MCP server that exposes the Lean language server (goals, diagnostics, hovers, search) to LLM agents. MIT; latest **0.33.0 (2026-11-03)**. — [PyPI](https://pypi.org/pypi/lean-lsp-mcp/json); repo https://github.com/oOo0oOo/lean-lsp-mcp
- **kimina-lean-server** (Project Numina) runs Lean verification at scale for RL and evaluation. Its client `kimina-client` was last released 0.2.1 (2025-07-29), MIT. — [PyPI](https://pypi.org/pypi/kimina-client/json); repo https://github.com/project-numina/kimina-lean-server
- **LeanDojo**: latest PyPI `lean-dojo` **4.20.0 (2025-06-30)**, MIT, with no 2026 release on PyPI. — [PyPI](https://pypi.org/pypi/lean-dojo/json)
- **Pantograph / PyPantograph**: the PyPI name "pantograph" belongs to an unrelated 2013 package. Activity of stanford-centaur/PyPantograph was not verified. — [PyPI (name collision)](https://pypi.org/pypi/pantograph/json)
- **Goedel-Prover-V2** (ICLR 2026) comes in 8B and 32B. The 8B scores 84.6% pass@32 on MiniF2F, beating DeepSeek-Prover-V2-671B at the same metric while being about 80x smaller. The 32B scores 88.1% pass@32 (90.4% with self-correction). On PutnamBench the 32B solves 43 at pass@32 (57 with self-correction), against DeepSeek-Prover-V2-671B's 22 at pass@32 (47 at pass@1024). Kimina-Prover 8B/70B score 78.3% and 84.0% pass@32 on MiniF2F. All figures are as self-reported in the Goedel paper. — [arXiv 2508.03613](https://arxiv.org/pdf/2508.03613), [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/13e8be77982beb73d7ed0bbf122f9f3c-Abstract-Conference.html)
- **DeepSeek-Prover-V2** (7B, 671B) uses RL for subgoal decomposition. — [arXiv 2504.21801](https://arxiv.org/pdf/2504.21801)
- **Pythagoras-Prover** (arXiv 2606.12594, June 2026) has 4B and 32B autoregressive models plus a 4B diffusion prover. The 32B scores 93.0% on MiniF2F-test and solves 93 of 672 on PutnamBench at pass@2048, which its authors call the best open-source PutnamBench result, ahead of Goedel-Prover-V2. Compute budgets differ, so this is not like-for-like, and weight availability was not verified. — [arXiv](https://arxiv.org/html/2606.12594v1)
- Other 2026 Lean work: **NanoProof**, an open and reproducible prover at 51.3% on MiniF2F-valid, not yet at IMO or Putnam level ([arXiv 2610.11605](https://arxiv.org/html/2610.11605v1)); **SorryDB**, a benchmark of real-world `sorry`s in Lean projects ([arXiv 2603.02668](https://arxiv.org/pdf/2603.02668)); **Numina Fuse**, interactive autoformalization ([arXiv 2610.33860](https://arxiv.org/pdf/2610.33860)); **MerLean-Prover**, a recursive looping harness ([arXiv 2605.26959](https://arxiv.org/pdf/2605.26959)); **Seed-Prover 1.5** (ByteDance, Dec 2025, weights not verified as open) ([arXiv 2512.17260](https://arxiv.org/pdf/2512.17260)).
- **OpenEvolve**, an open AlphaEvolve-style evolutionary code search. Apache-2.0; latest **0.4.1 (2026-11-02)**. — [PyPI](https://pypi.org/pypi/openevolve/json); repo https://github.com/algorithmicsuperintelligence/openevolve
- **ShinkaEvolve** (Sakana), a sample-efficient evolutionary program search. Apache-2.0; latest **0.0.8 (2026-11-13)**. — [PyPI](https://pypi.org/pypi/shinka-evolve/json); repo https://github.com/SakanaAI/ShinkaEvolve

### Inferences
- A recommended 2026 agent math pipeline: Lean 4 + Mathlib (the ground-truth checker), with lean-lsp-mcp for interactive proving inside a coding agent and LeanInteract or kimina-lean-server for batch or RL verification, then an open prover (Goedel-Prover-V2 32B as a baseline) for subgoals. For non-proof discovery (constructions, bounds), use OpenEvolve or ShinkaEvolve with a verifiable evaluator.
- MiniF2F is close to saturated (above 90%), so PutnamBench and SorryDB are the more informative 2026 benchmarks.

### Gaps
- The live PutnamBench leaderboard could not be fetched (trishullab.github.io was not resolvable from this session). Current open versus closed standings are unverified.
- Mathlib4 commit activity, Lean Copilot status and Kimina-Prover full-release weights were not checked.

## 3. Materials and chemistry computation for agents

### Takeaway
The Materials Project ecosystem is very active: pymatgen, atomate2, jobflow and mp-api all released in Oct–Dec 2026, and mp-api now ships an official MCP server. Universal ML interatomic potentials (MACE, fairchem/UMA, ORB, SevenNet) and Matbench Discovery are maintained. MatterGen and LLaMP had no 2026 PyPI release.

### Cited Findings
- **pymatgen** 2026.10.24 (2026-10-23), MIT. — [PyPI](https://pypi.org/pypi/pymatgen/json)
- **ASE** 3.30.0 (2026-11-27), LGPL-2.1+; source on GitLab (gitlab.com/ase/ase). — [PyPI](https://pypi.org/pypi/ase/json)
- **atomate2** 0.1.8 (2026-12-03) and **jobflow** 0.4.0 (2026-10-19), both BSD (LBNL). — [PyPI atomate2](https://pypi.org/pypi/atomate2/json), [PyPI jobflow](https://pypi.org/pypi/jobflow/json)
- **AiiDA (aiida-core)** 2.9.4 (2026-10-22), a provenance-tracked workflow engine that pairs with Quantum ESPRESSO plugins. — [PyPI](https://pypi.org/pypi/aiida-core/json)
- **mp-api** 0.47.3 (2026-12-18), BSD-3-Clause-LBNL. The Materials Project docs describe an official MCP server launched as the `mp_api.mcp.server` module (via uv), with the key passed as the MP_API_KEY env var. Search snippet only; the docs host was unreachable from this session. — [PyPI](https://pypi.org/pypi/mp-api/json), [MP docs (MCP)](https://docs.materialsproject.org/services/ml-and-ai-applications/mcp)
- Community MCP servers: `mcp-materials-project` (PyPI 0.2.0), heshamfs/mcp-materials-server, benedictdebrah/materials-project-mcp, and "matmcp", a laptop DFT workflow whose deterministic verifier layer decides what is true. All are small and unvetted. — [PyPI](https://pypi.org/project/mcp-materials-project/0.2.0/), [lobehub listing](https://lobehub.com/mcp/heshamfs-mcp-materials-server), [glama listing](https://glama.ai/mcp/servers/vaf6xh9d0j)
- **VASPilot** is an MCP-based multi-agent system for autonomous VASP runs. — [arXiv 2508.07035](https://arxiv.org/html/2508.07035v1)
- **MACE (mace-torch)** 0.3.17 (2026-10-27). — [PyPI](https://pypi.org/pypi/mace-torch/json)
- **fairchem-core** (Meta; UMA models) 2.27.0 (2026-12-17), MIT. Note that UMA model weights carry separate license terms (not verified here). — [PyPI](https://pypi.org/pypi/fairchem-core/json)
- **orb-models** 0.7.0 (2026-05-26), Apache-2.0; **SevenNet (sevenn)** 0.13.0 (2026-06-19), MIT. — [PyPI orb](https://pypi.org/pypi/orb-models/json), [PyPI sevenn](https://pypi.org/pypi/sevenn/json)
- **Matbench Discovery** 1.4.0 (2026-11-30), MIT, the standard leaderboard for universal MLIPs on stability prediction. — [PyPI](https://pypi.org/pypi/matbench-discovery/json)
- **MatterGen** (Microsoft, generative crystal design) 1.0.3 (2025-07-23), MIT, with no 2026 PyPI release. **LLaMP**, a Materials Project ReAct agent, 0.0.19 (2025-02-16), probably dormant. — [PyPI mattergen](https://pypi.org/pypi/mattergen/json), [PyPI llamp](https://pypi.org/pypi/llamp/json)
- A Jan 2026 paper in the Journal of Materials Informatics describes an LLM agent that builds simulation workflows from tools and databases. — [OAE Publish](https://www.oaepublish.com/articles/jmi.2025.69)

### Inferences
- Agent recipe: query mp-api through its MCP server → build or modify structures with pymatgen or ASE → cheap screening with a universal MLIP (MACE-MP, UMA, ORB or SevenNet, chosen by the Matbench Discovery ranking) → confirm with DFT through atomate2/jobflow or AiiDA + Quantum ESPRESSO, keeping a provenance record. Following the "matmcp" principle, deterministic checks should decide the truth, not the LLM.
- Results from universal MLIPs are screening hints, not discoveries. Claims of new stable materials need DFT confirmation and, ideally, experimental synthesis.

### Gaps
- QE (QEF/q-e on GitLab) release status and the UMA weight license were not verified.
- The official MP MCP server's tool list was not readable (docs host blocked).

## 4. Infrastructure: MCP servers, benchmarks, reproducibility, and 2026 recommendations

### Takeaway
Use arxiv-mcp-server and paperscraper for literature access and Inspect / inspect_evals to run benchmarks. LABBench2, CORE-Bench (via HAL), ScienceAgentBench, PaperBench, NatureBench and AstaBench are the main science-agent evaluations. Published scores are still low on reproduction-style tasks (CORE-Bench top was about 51% in the HAL snapshot).

### Cited Findings
- **arxiv-mcp-server** 0.8.2 (2026-10-08), Apache-2.0. — [PyPI](https://pypi.org/pypi/arxiv-mcp-server/json); repo https://github.com/blazickjp/arxiv-mcp-server
- **paperscraper** 1.1.0 (2026-10-08), MIT, scrapes PubMed, arXiv, bioRxiv, medRxiv and chemRxiv. — [PyPI](https://pypi.org/pypi/paperscraper/json)
- **inspect-ai** 0.3.298 (2026-12-16) and **inspect-evals** 0.30.0 (2026-11-23), both MIT, from the UK AISI eval framework, which hosts many agent benchmarks. — [PyPI inspect-ai](https://pypi.org/pypi/inspect-ai/json), [PyPI inspect-evals](https://pypi.org/pypi/inspect-evals/json)
- **CORE-Bench** has 270 tasks from 90 papers (computational reproducibility). In the HAL snapshot the top entry was CORE-Agent with Claude Opus 4.1 at 51.1%, and most entries scored 11–34% (2025-era numbers). — [CORE-Bench paper](https://arxiv.org/pdf/2409.11363), [HAL paper](https://arxiv.org/pdf/2510.11977)
- **LABBench2** (2026) has more than 1,900 tasks and is harder than LAB-Bench. — [arXiv 2604.09554](https://arxiv.org/html/2604.09554v2)
- **ScienceAgentBench** is tracked on the HAL leaderboard (accuracy against cost). — [HAL](https://hal.cs.princeton.edu/scienceagentbench)
- **AstaBench** (AI2) is a scientific research suite for rigorous agent benchmarking. — [arXiv 2510.21652](https://arxiv.org/pdf/2510.21652)
- **NatureBench** (June 2026) asks whether coding agents can match the published SOTA of Nature-family papers. — [arXiv 2606.24530](https://arxiv.org/pdf/2606.24530)
- **Scale AI AI4Sci-Bench**: its December 2026 round has 100 tasks, with 10 agent configurations each run 3 times; full results are in a gated dataset. — [README](https://raw.githubusercontent.com/scaleapi/ai4sci-benchmark-public/main/README.md)
- PaperBench (in openai/preparedness) has agents reproduce ICML papers from scratch against author rubrics; no 2026 scores were found. MLE-bench (openai/mle-bench) is not on PyPI, and its activity was not verified.

### Inferences
- **Most recommended in 2026** (on maintenance signals plus fit for coding agents): PaperQA + arxiv-mcp-server for literature; AI-Scientist-v3 as the end-to-end pipeline reference; lean-lsp-mcp + LeanInteract + Mathlib for math; OpenEvolve or ShinkaEvolve for verifiable algorithm discovery; mp-api MCP + pymatgen/ASE + atomate2/jobflow + MACE/fairchem for materials; Inspect/inspect_evals and HAL for evaluation.
- **Common limitations**: systems execute untrusted LLM-written code (sandboxing is required); novelty checking depends on rate-limited literature APIs; costs run to tens of dollars per run; benchmark scores are self-reported at mismatched compute budgets; frontier "AI scientist" capability (Kosmos, Robin endpoints) has moved behind commercial APIs; reproduction-style benchmarks remain far from solved.
- Reproducibility ledger practice: log seeds, environment, code hash, sealed evaluation and provenance (AiiDA-style), and keep claims tied to verifiers (the Lean kernel, DFT, held-out evals).

### Gaps
- Live 2026 leaderboard numbers for PaperBench, MLE-bench, ScienceAgentBench and LABBench2 were not retrieved.
- MCP servers for PubMed and Semantic Scholar were not individually verified this pass.
- No reproducibility-ledger standard specific to science agents was found.
