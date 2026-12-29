export const meta = {
  name: 'lcm-double-perovskite-screen',
  description: 'Design and prior-art-check ordered double-perovskite candidates for room-temperature Luttinger-compensated (unipolar) magnetic semiconductors',
  phases: [
    { title: 'Design', detail: 'three independent candidate generators (electron count, synthesis/ordering, band-edge level ordering)' },
    { title: 'Critique', detail: 'completeness + correctness critic on the merged list' },
    { title: 'Prior art', detail: 'per-batch literature check: synthesized? ordered? magnetism? computed band edges?' },
  ],
}

const CONTEXT = `
GOAL. We are screening for a room-temperature Luttinger-compensated magnetic (LCM) semiconductor that is UNIPOLAR:
net moment exactly zero by electron count (two inequivalent magnetic ions with equal spin S, coupled antiparallel, insulating
=> Luttinger theorem fixes the net moment at 0), spin-split bands, and BOTH band edges (valence-band max and conduction-band
min) in the SAME spin channel, ordering temperature above 300 K. The host family is the B-site rock-salt-ordered double
perovskite A2BB'O6 (also AA'BB'O6 with mixed A sites, and closely related ordered oxides if they fit).

WHAT WE ALREADY KNOW (do not re-propose as new; use as the reference case):
- Sr2CrRuO6 (Cr3+ d3 S=3/2, Ru5+ d3 S=3/2, antiparallel). Our DFT: compensated, FiM 265 meV/ion below FM, gap in every
  corrected method; conduction edge = Ru minority t2g in the Cr-majority channel (robust, ~1 eV window); valence edge
  contested: HSE06 unipolar by 0.23 eV (top = Cr t2g-O 2p), PBE+U/U+V with linear-response U bipolar by 0.07-0.11 eV.
  Never synthesized B-site ordered (ambient-pressure attempt failed, Mandal 2008); reported samples B-site disordered.
- Sr2CrOsO6: synthesized, ordered, T_C 725 K, insulating, but bipolar edges in our PBE+U and SOC leaves a net moment.
- Mechanism of unipolarity in d3/d3: valence top from the ion B whose occupied majority t2g is HIGHER in energy (3d, low
  oxidation state), conduction bottom from the minority t2g of the other ion B' (4d/5d, high oxidation state, deep levels).
  Because B and B' are antiparallel, B-majority = B'-minority channel, so both edges share one spin channel.
- Prior screens: Cui, Liu, Delin & Wang arXiv:2606.00409 (Materials Project, 11 Luttinger-compensated ferrimagnets incl.
  AlFeO3, GaFeO3, Co2SiO4, FeSbO4, Cr(PO3)2..., none unipolar on both sides); Vals.ai ledger (YBaMnFeO5 oxygen-deficient
  112 perovskite; KV[Cr(CN)6] cyanide d3/d3 analogue); Guo et al. arXiv:2502.18136 (Mn(CN)2, Co(CN)2); LaMn2SbO6
  (LCM, T_N 48 K). Sr2CrRuO6 is absent from Cui et al. and the ledger, so double perovskites missing from the Materials
  Project's magnetic set are the gap we target.
`

const CAND = {
  type: 'object',
  properties: {
    candidates: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          formula: { type: 'string', description: 'e.g. Ca2CrOsO6 or LaSrCrRuO6' },
          B: { type: 'string' }, B_ox: { type: 'integer' }, B_dn: { type: 'integer', description: 'd-electron count' },
          Bp: { type: 'string' }, Bp_ox: { type: 'integer' }, Bp_dn: { type: 'integer' },
          spin_B: { type: 'number' }, spin_Bp: { type: 'number' },
          coupling: { type: 'string', description: 'expected B-O-Bprime coupling (antiparallel/parallel/uncertain) and Goodenough-Kanamori reasoning' },
          unipolar_case: { type: 'string', description: 'why (or whether) VBM and CBM could share a spin channel: which ion forms each edge' },
          ordering: { type: 'string', description: 'drivers for rock-salt B-site order: charge difference, size difference, known synthesis routes' },
          soc_risk: { type: 'string', description: 'risk that spin-orbit coupling or orbital moments break compensation' },
          priority: { type: 'integer', description: '1 (best) - 5' },
        },
        required: ['formula', 'B', 'B_ox', 'B_dn', 'Bp', 'Bp_ox', 'Bp_dn', 'spin_B', 'spin_Bp', 'coupling', 'unipolar_case', 'ordering', 'soc_risk', 'priority'],
      },
    },
  },
  required: ['candidates'],
}

const LENSES = [
  { key: 'electron-count', text: `Lens: systematic ELECTRON-COUNT enumeration. Enumerate every charge-balanced A2BB'O6 / AA'BB'O6 oxide
(A = Ca, Sr, Ba, La, Y, Bi, Pb, Na/K with Ln, etc.) where B and B' carry the SAME spin S (d1/d1, d2/d2, d3/d3, d5/d5 high-spin,
d3/d7 ls?, etc., and mixed d^n with equal S such as d2 t2g^2 vs d8 eg^2), and Goodenough-Kanamori predicts ANTIPARALLEL
180-degree B-O-B' coupling. Reject pairs whose coupling is expected ferromagnetic (e.g. half-filled eg with empty eg on the partner).` },
  { key: 'synthesis', text: `Lens: SYNTHESIS AND B-SITE ORDER. Start from compounds that are actually known (synthesized, ideally
with measured rock-salt order: ambient, high-pressure, thin film) and from compositions with strong ordering drivers
(charge difference >= 2, large ionic-radius difference). Keep only those whose B/B' could be equal-spin and antiparallel.
Include known compensated or nearly compensated ferrimagnetic double perovskites and say what is known about them.` },
  { key: 'band-edges', text: `Lens: BAND-EDGE LEVEL ORDERING. Using the d3/d3 mechanism given above, reason about which equal-spin,
antiparallel B/B' pairs put the occupied majority states of one ion highest AND the empty minority states of the OTHER ion
lowest, with a real gap (avoid half-metals and Mott pairs whose edges are both on one ion with opposite spins). Consider 3d/4d,
3d/5d, and 3d/3d pairs; flag pairs where strong SOC (5d, Ir, Os) would spoil compensation.` },
]

phase('Design')
const designs = await parallel(LENSES.map(l => () => agent(
  `${CONTEXT}\nYou are one of three independent candidate designers. ${l.text}\n` +
  `Propose 6-12 candidates (exclude Sr2CrRuO6 itself, but you may include its Ca/Ba/mixed-A variants and Sr2CrOsO6 relatives).
Be correct about oxidation states, d counts and spin states (state low-spin vs high-spin). You may use web search to check facts,
but this stage is design: be concrete and honest about uncertainty. Return structured candidates.`,
  { label: `design:${l.key}`, phase: 'Design', schema: CAND })))

// merge + dedup by normalized formula (genuine cross-item step)
const norm = f => f.replace(/\s+/g, '').toLowerCase()
const merged = new Map()
for (const [i, d] of designs.entries()) {
  if (!d) continue
  for (const c of d.candidates) {
    const k = norm(c.formula)
    if (!merged.has(k)) merged.set(k, { ...c, proposed_by: [LENSES[i].key] })
    else { const m = merged.get(k); m.proposed_by.push(LENSES[i].key); m.priority = Math.min(m.priority, c.priority) }
  }
}
let list = [...merged.values()]
log(`${list.length} distinct candidates from ${designs.filter(Boolean).length} designers`)

phase('Critique')
const CRIT = {
  type: 'object',
  properties: {
    remove: { type: 'array', items: { type: 'object', properties: { formula: { type: 'string' }, reason: { type: 'string' } }, required: ['formula', 'reason'] } },
    corrections: { type: 'array', items: { type: 'object', properties: { formula: { type: 'string' }, fix: { type: 'string' } }, required: ['formula', 'fix'] } },
    add: CAND.properties.candidates,
  },
  required: ['remove', 'corrections', 'add'],
}
const crit = await agent(
  `${CONTEXT}\nYou are an adversarial completeness-and-correctness critic. Here is the merged candidate list (JSON):\n` +
  JSON.stringify(list.map(c => ({ formula: c.formula, B: `${c.B}${c.B_ox}+ d${c.B_dn} S=${c.spin_B}`, Bp: `${c.Bp}${c.Bp_ox}+ d${c.Bp_dn} S=${c.spin_Bp}`, coupling: c.coupling, unipolar_case: c.unipolar_case }))) +
  `\n(1) REMOVE entries with wrong charge balance, wrong d counts/spin states, unequal spins, or coupling that is clearly
ferromagnetic by Goodenough-Kanamori or known experiment (check experiments with web search where you can).
(2) CORRECTIONS for fixable errors. (3) ADD families the designers missed (at most 6), in the same schema. Be strict.`,
  { label: 'critic', phase: 'Critique', schema: CRIT })
if (crit) {
  const rm = new Set(crit.remove.map(r => norm(r.formula)))
  const removed = list.filter(c => rm.has(norm(c.formula))).map(c => c.formula)
  list = list.filter(c => !rm.has(norm(c.formula)))
  for (const fx of crit.corrections) { const c = list.find(x => norm(x.formula) === norm(fx.formula)); if (c) c.critic_fix = fx.fix }
  for (const a of crit.add) if (!list.some(x => norm(x.formula) === norm(a.formula))) list.push({ ...a, proposed_by: ['critic'] })
  log(`critic removed ${removed.length} (${removed.join(', ')}), added ${crit.add.length}`)
}
list.sort((a, b) => a.priority - b.priority)

phase('Prior art')
const PA = {
  type: 'object',
  properties: {
    results: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          formula: { type: 'string' },
          synthesized: { type: 'string', description: 'yes / no / unknown, with route (ambient, high pressure, film)' },
          b_site_order: { type: 'string', description: 'measured degree of B-site order, or unknown' },
          structure: { type: 'string' },
          magnetism_exp: { type: 'string', description: 'measured order type, T_C/T_N, net moment' },
          transport_gap_exp: { type: 'string' },
          computed: { type: 'string', description: 'prior first-principles results: method, gap, compensation, band-edge spin channels' },
          in_prior_screens: { type: 'string', description: 'present in Cui et al. 2026 / Vals ledger / Materials Project, if determinable' },
          already_answered: { type: 'string', description: 'is the unipolar-LCM question already answered by prior work? yes/partly/no' },
          verdict: { type: 'string', description: 'worth computing? and why' },
          sources: { type: 'array', items: { type: 'string' }, description: 'URLs actually opened or returned by search' },
        },
        required: ['formula', 'synthesized', 'b_site_order', 'magnetism_exp', 'computed', 'already_answered', 'verdict', 'sources'],
      },
    },
  },
  required: ['results'],
}
const BATCH = 3
const batches = []
for (let i = 0; i < list.length; i += BATCH) batches.push(list.slice(i, i + BATCH))
log(`prior-art check: ${list.length} candidates in ${batches.length} batches`)
const pa = await pipeline(batches, b => agent(
  `${CONTEXT}\nPRIOR-ART CHECK. For each compound below, find what is already known, using web search and by opening sources
(arxiv.org abstract/html pages, publisher abstracts, OpenAlex api.openalex.org). Distinguish verified facts (you opened or saw
the source text) from inferences, and say 'unknown' rather than guess. Key questions: synthesized? degree of B-site order?
measured magnetic order and temperature, net moment? insulating? any DFT/HSE study of its band edges or compensation?
Already in Cui et al. arXiv:2606.00409 or the Vals ledger? Is the unipolar-LCM question already answered?\n` +
  `Compounds: ${JSON.stringify(b.map(c => ({ formula: c.formula, B: `${c.B}${c.B_ox}+`, Bp: `${c.Bp}${c.Bp_ox}+`, note: c.critic_fix || '' })))}`,
  { label: `prior-art:${b.map(c => c.formula).join(',')}`, phase: 'Prior art', schema: PA }))

const byF = new Map()
for (const r of pa.filter(Boolean)) for (const x of r.results) byF.set(norm(x.formula), x)
const missing = list.filter(c => !byF.has(norm(c.formula))).map(c => c.formula)
if (missing.length) log(`no prior-art result returned for: ${missing.join(', ')}`)
return { candidates: list.map(c => ({ ...c, prior_art: byF.get(norm(c.formula)) || null })), critic: crit, missing_prior_art: missing }
