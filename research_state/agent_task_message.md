# Agent task message (EBCR-001) — activation 3767

## Read first (required)
- `research_state/agent_handoff.md` — activation 3766 completion record appended at end of file. See also `research_state/agent_task_message.md` (activation 3767, this file).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v80 at 2026-12-12T08:09:26Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v81 (ranks 2026–2050) is NOT actionable before ≈2026-12-12T11:44:26Z.**
- If `date -u` is **before** 2026-12-12T11:44:26Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit. Do not wait or tight-poll for the gate to open within the same activation.
- If `date -u` is **at/after** ≈2026-12-12T11:44:26Z: gate is met — proceed to objective (a) below.

## Cheap check (only something to run if not yet due)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state apart from handoff/task-message updates, if uncommitted
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v76.json   # expect 018530bff8f1f3a253bf3efb186b7932075053490b3b75925b7d0227e50a9717
sha256sum research_state/universe_frontier_advance_v77.json   # expect 97a5cd2146f396fccbf4bf2280d45306fb08d8647fca669959a2b703bd876349
sha256sum research_state/universe_frontier_advance_v78.json   # expect 418dbc6359e7a2ccc0f11a80161ccdb5d87796d67386500e25d29a86db2be223
sha256sum research_state/universe_frontier_advance_v79.json   # expect 73802a7578934a88127da02954a8affcd4262bdf9a3aec8b22161da1a4d9a1b2 (actual on-disk; NOTE: activation 3759 record recorded `04dc79af036d57e264b6b8d080100efb54e0ec84200dffc2f8586562fba70078` — discrepancy noted at activation 3760, file content unchanged since creation)
sha256sum research_state/universe_frontier_advance_v80.json   # expect 4ad21b00ee36f88b79f05a102390f82d42e2b86a10ebd640b92972aa24eb19f9
```

## Objective (activation 3767), priority order
- **(a) Frontier advance v81 — ranks 2026–2050** — ONLY if now ≥ ≈2026-12-12T11:44:26Z. Follow the v80 procedure (`scripts/advance_frontier_v80.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v80 observed-id union = 1705 known ids), write `research_state/universe_frontier_advance_v81.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V81`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (3767 if this activation executes it). Cursor → `discovered_id_count`, `top_rank_covered` 2050, next batch 2051–2075. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v80; candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 3764; re-run only when code/test/config changes.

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

## Verified baseline (activation 3766, 2026-12-12T09:05:43Z)
- NO-OP: clock gate NOT met (2026-12-12T09:03:29Z–09:05:43Z < ≈2026-12-12T11:44:26Z; ~2 h 39 m remaining). No CoinPaprika probe for v81; v81 artifact absent (expected). Cheap checks: config and frontier v76–v80 sha256 all match expected values above (v79 on-disk `73802a75…` vs 3759-recorded `04dc79af…` discrepancy preserved as noted); git status clean before handoff/task-message update; `git diff --check` exit 0.
- v80 delivered (activation 3763) via new script `scripts/advance_frontier_v80.py`. Fresh CoinPaprika `/v1/coins` retrieval at 2026-12-12T08:09:26.850474Z, HTTP 200. response_sha256 `6c973c5e65dd12f4fcc6b6c2226d3f397e4e3e268419f258901aea0a51df52fa`; total_items_in_response 63075; ranked_items_in_response 11798 (source-behavior change from 12,424 at v79, recorded). Known-id union reconstructed v1–v79 = 1686 ids. Window 2001–2025 fully populated 25/25; net_new_candidates 19; duplicates_skipped_count 6; symbol_collisions 0.
- Cursor advanced: `discovered_id_count` 1705, `top_rank_covered` 2025, next batch 2026–2050, `rank_frontier_exhausted` false.
- Artifact: `research_state/universe_frontier_advance_v80.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V80`, status `rank_unverified_discovery_only`, task_activation 3763. Artifact file sha256 `4ad21b00ee36f88b79f05a102390f82d42e2b86a10ebd640b92972aa24eb19f9`; compact content sha256 `74b049312238b9f44bae69585063cb354798078d9beb1f4f91bea26615ee2792` (recorded externally in the handoff; not stored self-referentially in the artifact).
- Tests: **18 passed** at activation 3764 (not re-run at 3765/3766 — no code/test/config change); grid manifest 324 cells / `config_sha256 55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 2025 (no tight polling; cooldown until ≈2026-12-12T11:44:26Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,424 at v79, 11,798 at v80); v79 artifact hash discrepancy with activation-3759-recorded value (see above).

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
