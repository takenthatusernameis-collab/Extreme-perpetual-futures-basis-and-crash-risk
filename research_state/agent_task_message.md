# Agent task message (EBCR-001) — activation 3761

## Read first (required)
- `research_state/agent_handoff.md` — activation 3760 NO-OP record appended at end of file. See also `research_state/agent_task_message.md` (activation 3761, this file).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v79 at 2026-12-11T19:14:57Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v80 (ranks 2001–2025) is NOT actionable before ≈2026-12-11T22:44:57Z.**
- If `date -u` is **before** 2026-12-11T22:44:57Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit. Do not wait or tight-poll for the gate to open within the same activation.
- If `date -u` is **at/after** ≈2026-12-11T22:44:57Z: gate is met — proceed to objective (a) below.

## Cheap check (only something to run if not yet due)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state apart from handoff/task-message updates, if uncommitted
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v76.json   # expect 018530bff8f1f3a253bf3efb186b7932075053490b3b75925b7d0227e50a9717
sha256sum research_state/universe_frontier_advance_v77.json   # expect 97a5cd2146f396fccbf4bf2280d45306fb08d8647fca669959a2b703bd876349
sha256sum research_state/universe_frontier_advance_v78.json   # expect 418dbc6359e7a2ccc0f11a80161ccdb5d87796d67386500e25d29a86db2be223
sha256sum research_state/universe_frontier_advance_v79.json   # expect 73802a7578934a88127da02954a8affcd4262bdf9a3aec8b22161da1a4d9a1b2 (actual on-disk at activation 3760; NOTE: activation 3759 record recorded `04dc79af036d57e264b6b8d080100efb54e0ec84200dffc2f8586562fba70078` — discrepancy noted at activation 3760, file content unchanged since creation)
```

## Objective (activation 3761), priority order
- **(a) Frontier advance v80 — ranks 2001–2025** — ONLY if now ≥ ≈2026-12-11T22:44:57Z. Follow the v79 procedure (`scripts/advance_frontier_v79.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v79 observed-id union = 1686 known ids), write `research_state/universe_frontier_advance_v80.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V80`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (3761 if this activation executes it). Cursor → `discovered_id_count`, `top_rank_covered` 2025, next batch 2026–2050. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (12,424 at v79).
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v79; candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 3759; re-run only when code/test/config changes.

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

## Verified baseline (activation 3760, 2026-12-11T19:16:59Z)
- Clock: v79 delivered (activation 3759); v80 gate ≈2026-12-11T22:44:57Z.
- Cheap checks verified at 3760: config sha256 `753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16` matches; git status clean; git diff --check exit 0; frontier v76 sha256 `018530bff8f1f3a253bf3efb186b7932075053490b3b75925b7d0227e50a9717`; frontier v77 sha256 `97a5cd2146f396fccbf4bf2280d45306fb08d8647fca669959a2b703bd876349`; frontier v78 sha256 `418dbc6359e7a2ccc0f11a80161ccdb5d87796d67386500e25d29a86db2be223`; frontier v79 artifact present (mtime 2026-12-11T19:14:57Z) but actual sha256 `73802a7578934a88127da02954a8affcd4262bdf9a3aec8b22161da1a4d9a1b2` differs from `04dc79af036d57e264b6b8d080100efb54e0ec84200dffc2f8586562fba70078` recorded at 3759 — discrepancy noted, file unchanged since creation; v80 artifact absent (expected).
- Frontier v79: cursor `discovered_id_count` 1686, `top_rank_covered` 2000, next batch 2001–2025, `rank_frontier_exhausted` false; source `https://api.coinpaprika.com/v1/coins`, 63,075 total / 12,424 ranked (rank ≥ 1) at this retrieval; window 1976–2000 fully populated (25/25), 25 net-new, 0 duplicates, 0 symbol collisions.
- Tests: **18 passed** at activation 3759; grid manifest 324 cells / `config_sha256 55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`. Not re-run at 3760 (no code/test/config change).

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 2000 (no tight polling; cooldown until ≈2026-12-11T22:44:57Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval; v79 artifact hash discrepancy with activation-3759-recorded value (see above).

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
