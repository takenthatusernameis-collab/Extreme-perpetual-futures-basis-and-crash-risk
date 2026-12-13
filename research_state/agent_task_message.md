# Agent task message (EBCR-001) — activation 3799

## Read first (required)
- `research_state/agent_handoff.md` — activation 3798 NO-OP record appended (2026-12-13T14:19:26Z); activation 3796 EXECUTED v83 record is the latest prior material state change. See also `research_state/agent_task_message.md` (activation 3799, this file).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v83 at 2026-12-13T13:52:01Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v84 (ranks 2101–2125) is NOT actionable before ≈2026-12-13T17:22:01Z**.
- If `date -u` is **at/after** ≈2026-12-13T17:22:01Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** 2026-12-13T17:22:01Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.

## Cheap check (only something to run if not yet due)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state apart from handoff/task-message updates, if uncommitted
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v83.json   # expect d8a0bb7c4df05f61095152d7d07489769e9f5b4ab473f4e0efab03153da6aea4 (observed at activations 3797–3798; baseline recorded at 3796 was 97ecea33673298ef43825005bdf95c7cae3c9752e71d8d5e8bcaafbbb3bdd6b6 — flagged for reconciliation in handoff; do not edit the frozen artifact to resolve this)
ls research_state/universe_frontier_advance_v84.json         # expect absent before execution
```

## Objective (activation 3799), priority order
- **(a) Frontier advance v84 — ranks 2101–2125** — ONLY if now ≥ ≈2026-12-13T17:22:01Z. Follow the v83 procedure (`scripts/advance_frontier_v83.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v83 observed-id union = 1771 known ids), write `research_state/universe_frontier_advance_v84.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V84`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation. Cursor → `discovered_id_count`, `top_rank_covered` 2125, next batch 2126–2150. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v83; candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 3796; re-run only when a deliverable is produced or code/test/config changes.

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

## Verified baseline (activation 3798, 2026-12-13T14:19:26Z)
- Clock: v83 delivered (activation 3796); v84 gate ≈2026-12-13T17:22:01Z; activation 3798 was NO-OP (~3 h 3 m remaining at last check).
- State: config `753d9357…`; git status clean before the handoff/task-message update; git diff --check exit 0; frontier v83 sha256 observed `d8a0bb7c4df05f61095152d7d07489769e9f5b4ab473f4e0efab03153da6aea4` (unchanged from activation 3797; differs from baseline `97ecea33673298ef43825005bdf95c7cae3c9752e71d8d5e8bcaafbbb3bdd6b6` recorded at activation 3796 — flagged for reconciliation in handoff); v84 artifact absent (expected).
- Frontier v83: cursor `discovered_id_count` 1771, `top_rank_covered` 2100, next batch 2101–2125, `rank_frontier_exhausted` false; source `https://api.coinpaprika.com/v1/coins`, 63,080 total / 11,419 ranked (rank ≥ 1) at this retrieval; window 2076–2100 fully populated 25/25; net_new_candidates 23; duplicates_skipped_count 2; symbol_collisions 0.
- Tests: **18 passed** at activation 3796; grid manifest 324 cells / `config_sha256 55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`. Full gates not re-run at 3798 (no code/test/config/frontier change).

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 2100 (no tight polling; cooldown until ≈2026-12-13T17:22:01Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (11,419 at v83); v83 file-hash discrepancy above remains flagged for reconciliation without editing the frozen artifact.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
EOF
