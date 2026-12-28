# Initial task message — activation 4378 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — latest record: Activation 4377 completion (2026-12-28T10:11:45Z): v140 (ranks 3501–3525) NOT executed (clock gate not met); v139 (ranks 3476–3500) EXECUTED at activation 4376 (2026-12-28T10:11:12.239167Z); cursor `discovered_id_count` 2783 / `top_rank_covered` 3500 / next batch 3501–3525 / `rank_frontier_exhausted` false. See this file for activation 4378.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` and `resumable-research-operations` before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v139 at 2026-12-28T10:11:12.239167Z**. Cooldown ≈3.5 h.
- **Frontier advance v140 (ranks 3501–3525) is actionable at/after ≈2026-12-28T13:41:12Z**.
- If `date -u` is at/after that time: gate met — proceed to objective (a).
- If before: run cheap check, then exit NO-OP.

## Objective (activation 4378)
- (a) Frontier advance v140 — ranks 3501–3525, ONLY if gate met. Follow v139 procedure (`scripts/advance_frontier_v139.py`), with corrections: fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; dedup against reconstructed v1–v139 known-id union = 2783 known ids; write `research_state/universe_frontier_advance_v140.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V140`, status `rank_unverified_discovery_only`, `task_activation` = 4378; create `scripts/advance_frontier_v140.py`; record exact on-disk file sha256 + compact content sha256; cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3525, next batch 3526–3550, `rank_frontier_exhausted` false.
- (b) Other permitted task only if new input/source.
- (c) NO-OP per clock gate.

## Do NOT re-run completed work
Frontier advances v1–v139; test gate verified at activation 4365: 324 cells / 18 passed; re-run full suite only when a deliverable is produced.

## Preserve invariants
Exclusions n=336; integrated 5,010 rows / 5,346 basis observations; anchor co-primary adjusted p-values `crash_incidence_15pct` 0.24830545694889028 and `expected_shortfall_5pct_forward_mae` 0.9485; H001 `tested_not_supported`; H002/H003/H004 `registered_secondary_not_tested`; `next_hypothesis_sequence` 5.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
