# Agent task message (EBCR-001) — activation 3576

## Read first (required)
- `research_state/agent_handoff.md` — activation 3575 (NO-OP; clock gate not met) → activation 3576.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v63 at 2026-12-05T12:46:38Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v64 (ranks 1601–1625) is NOT actionable before ≈2026-12-05T16:16:38Z.**
- If `date -u` is **before** 2026-12-05T16:16:38Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll.

## Cheap check (only something to run if not yet due)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state; a checkpoint of only handoff/task-message files is state-neutral
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v63.json   # expect 6e6cb01e4bf67fae9cbf83a8d4c6cf11393a8e0ff28eb5f35e081f0b5d89e47b
```

## Objective (activation 3576), priority order
- **(a) Frontier advance v64 — ranks 1601–1625** — ONLY if now ≥ ≈2026-12-05T16:16:38Z. Follow the v63 procedure: fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v63 observed-id union = 1,345 known ids), write `research_state/universe_frontier_advance_v64.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V64`, status `rank_unverified_discovery_only`. Cursor → `discovered_id_count`, `top_rank_covered` 1625, next batch 1626–1650. Record both hashes externally in the handoff; do not store self-referential hash fields. Record `total_items_in_response` and `ranked_items_in_response` (rank ≥ 1) each retrieval; the ranked count varies per retrieval (14,869 at v63).
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v63; candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 3570; re-run only when code/test/config changes.

## Blocked without stated precondition
- EBCR-H002/H003: needs new experiment ID, independent preregistered rationale, NEW anchor/config.
- EBCR-H004: status change requires separate preregistration decision.
- Promotion of candidate→perp mapping / lifecycle status out of discovery_only_unverified / PIT-unverified is a separate registration decision.
- PIT historical rank remains CLOSED.

## Preserve invariants (must remain true and unchanged)
Exclusions n=336 (28 `basis_incomplete` + 308 `incomplete_forward_horizon`); integrated 5,010 rows / 5,346 basis observations; anchor co-primary adjusted p-values `crash_incidence_15pct` 0.24830545694889028 and `expected_shortfall_5pct_forward_mae` 0.9485; EBCR-H001 `tested_not_supported`; EBCR-H002/H003/H004 `registered_secondary_not_tested`; `next_hypothesis_sequence` 5. No frozen artifact edits, no preregistration from grid hits, no deletion or rewriting of null/contradictory/failed evidence.

## Required checks (only when a deliverable is produced)
```bash
python3 scripts/generate_grid_manifest.py --output /tmp/basis-grid-manifest.json   # expect 324 cells, config_sha256 55caedf8…
python3 -m venv .venv && .venv/bin/python -m pip install -q pytest                 # .venv is gitignored; recreate if absent
.venv/bin/python -m pytest -q tests                                                # expect 18 passed
git diff --check
```

## Verified baseline (activation 3575, 2026-12-05T12:54:21Z)
- Clock: v63 delivered (activation 3570); v64 gate ≈2026-12-05T16:16:38Z. Activation 3574 was NO-OP (gate not met); activation 3575 was NO-OP (gate not met); state unchanged since 3573.
- State: config `753d9357…`; git status clean; git diff --check exit 0; frontier v63 sha256 `6e6cb01e4b…89e47b`; v64 artifact absent (expected).
- Frontier v63: cursor `discovered_id_count` 1345, `top_rank_covered` 1600, next batch 1601–1625, `rank_frontier_exhausted` false; source `https://api.coinpaprika.com/v1/coins`, 62,993 total / 14,869 ranked (rank ≥ 1) at this retrieval; window 1576–1600 fully populated (25/25), 12 net-new, 13 duplicates.
- Tests: **18 passed** at activation 3570; grid manifest 324 cells / `config_sha256 55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 1600 (no tight polling; cooldown until ≈2026-12-05T16:16:38Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.