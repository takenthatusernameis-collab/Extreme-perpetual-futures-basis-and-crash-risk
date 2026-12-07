# Agent task message (EBCR-001) — activation 3647

## Read first (required)
- `research_state/agent_handoff.md` — activation 3646 (NO-OP; clock gate not met) → activation 3647.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v70 at 2026-12-07T22:42:31Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v71 (ranks 1776–1800) is NOT actionable before ≈2026-12-08T02:12:31Z.**
- If `date -u` is **before** 2026-12-08T02:12:31Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll.

## Cheap check (only something to run if not yet due)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state; a checkpoint of only handoff/task-message files is state-neutral
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v70.json   # expect 9ece2dece330c658bdd548f3764cc4ddf62374f624f35496bf455a23d44d83d6
```

## Objective (activation 3647), priority order
- **(a) Frontier advance v71 — ranks 1776–1800** — ONLY if now ≥ ≈2026-12-08T02:12:31Z. Follow the v70 procedure: fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1-v70 observed-id union = 1491 known ids), write `research_state/universe_frontier_advance_v71.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V71`, status `rank_unverified_discovery_only`. Cursor → `discovered_id_count`, `top_rank_covered` 1800, next batch 1801–1825. Record both hashes externally in the handoff; do not store self-referential hash fields. Record `total_items_in_response` and `ranked_items_in_response` (rank ≥ 1) each retrieval.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v70; candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed; re-run only when code/test/config changes.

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

## Verified baseline (activation 3646, 2026-12-07T23:07:10Z)
- Clock: v70 delivered (activation 3639); v71 gate ≈2026-12-08T02:12:31Z.
- State: config `753d9357…`; git status clean; git diff --check exit 0; frontier v70 sha256 `9ece2dece330c658bdd548f3764cc4ddf62374f624f35496bf455a23d44d83d6`; v71 artifact absent (expected).
- Frontier v70: cursor `discovered_id_count` 1491, `top_rank_covered` 1775, next batch 1776–1800, `rank_frontier_exhausted` false; source `https://api.coinpaprika.com/v1/coins`, 63010 total / 11801 ranked (rank ≥ 1) at this retrieval; window 1751–1775 fully populated (25/25), 24 net-new, 1 duplicate (`dome-everdome`).
- Tests: **18 passed**; grid manifest 324 cells / `config_sha256 55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 1775 (no tight polling; cooldown until ≈2026-12-08T02:12:31Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
EOF

## Read first (required)
- `research_state/agent_handoff.md` — activation 3645 (NO-OP; clock gate not met) → activation 3646.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v70 at 2026-12-07T22:42:31Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v71 (ranks 1776–1800) is NOT actionable before ≈2026-12-08T02:12:31Z.**
- If `date -u` is **before** 2026-12-08T02:12:31Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll.

## Cheap check (only something to run if not yet due)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state; a checkpoint of only handoff/task-message files is state-neutral
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v70.json   # expect 9ece2dece330c658bdd548f3764cc4ddf62374f624f35496bf455a23d44d83d6
```

## Objective (activation 3646), priority order
- **(a) Frontier advance v71 — ranks 1776–1800** — ONLY if now ≥ ≈2026-12-08T02:12:31Z. Follow the v70 procedure: fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1-v70 observed-id union = 1491 known ids), write `research_state/universe_frontier_advance_v71.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V71`, status `rank_unverified_discovery_only`. Cursor → `discovered_id_count`, `top_rank_covered` 1800, next batch 1801–1825. Record both hashes externally in the handoff; do not store self-referential hash fields. Record `total_items_in_response` and `ranked_items_in_response` (rank ≥ 1) each retrieval.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v70; candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed; re-run only when code/test/config changes.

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

## Verified baseline (activation 3645, 2026-12-07T22:59:42Z)
- Clock: v70 delivered (activation 3639); v71 gate ≈2026-12-08T02:12:31Z.
- State: config `753d9357…`; git status clean; git diff --check exit 0; frontier v70 sha256 `9ece2dece330c658bdd548f3764cc4ddf62374f624f35496bf455a23d44d83d6`; v71 artifact absent (expected).
- Frontier v70: cursor `discovered_id_count` 1491, `top_rank_covered` 1775, next batch 1776–1800, `rank_frontier_exhausted` false; source `https://api.coinpaprika.com/v1/coins`, 63010 total / 11801 ranked (rank ≥ 1) at this retrieval; window 1751–1775 fully populated (25/25), 24 net-new, 1 duplicate (`dome-everdome`).
- Tests: **18 passed**; grid manifest 324 cells / `config_sha256 55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 1775 (no tight polling; cooldown until ≈2026-12-08T02:12:31Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
EOF