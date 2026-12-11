# Agent task message (EBCR-001) — activation 3759

## Read first (required)
- `research_state/agent_handoff.md` — activation 3758 NO-OP record (2026-12-11T19:13:41Z) appended at end of file; activation 3734 EXECUTED v78 record is the latest material state change. See also `research_state/agent_task_message.md` (activation 3759, this file).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v78 at 2026-12-11T15:44:14Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v79 (ranks 1976–2000) is NOT actionable before ≈2026-12-11T19:14:14Z.**
- If `date -u` is **before** 2026-12-11T19:14:14Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit. Do not wait or tight-poll for the gate to open within the same activation.
- If `date -u` is **at/after** ≈2026-12-11T19:14:14Z: gate is met — proceed to objective (a) below.

## Cheap check (only something to run if not yet due)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state apart from handoff/task-message updates, if uncommitted
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v76.json   # expect 018530bff8f1f3a253bf3efb186b7932075053490b3b75925b7d0227e50a9717
sha256sum research_state/universe_frontier_advance_v77.json   # expect 97a5cd2146f396fccbf4bf2280d45306fb08d8647fca669959a2b703bd876349
sha256sum research_state/universe_frontier_advance_v78.json   # expect 418dbc6359e7a2ccc0f11a80161ccdb5d87796d67386500e25d29a86db2be223
```

## Objective (activation 3759), priority order
- **(a) Frontier advance v79 — ranks 1976–2000** — ONLY if now ≥ ≈2026-12-11T19:14:14Z. Follow the v78 procedure (`scripts/advance_frontier_v78.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v78 observed-id union = 1661 known ids), write `research_state/universe_frontier_advance_v79.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V79`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (3759 if this activation executes it). Cursor → `discovered_id_count`, `top_rank_covered` 2000, next batch 2001–2025. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (12,438 at v78).
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v78; candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 3734; re-run only when code/test/config changes.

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

## Verified baseline (activation 3758, 2026-12-11T19:13:41Z)
- Clock: v78 delivered (activation 3734); v79 gate ≈2026-12-11T19:14:14Z; 3758 was a NO-OP before the gate (<1 m remaining at check, 19:13:41Z; did not wait/tight-poll).
- Cheap checks verified at 3758: config sha256 `753d9357…` matches; git status clean before the handoff/task-message update; git diff --check exit 0; frontier v76 sha256 `018530bff8f1f3a253bf3efb186b7932075053490b3b75925b7d0227e50a9717`; frontier v77 sha256 `97a5cd2146f396fccbf4bf2280d45306fb08d8647fca669959a2b703bd876349`; frontier v78 sha256 `418dbc6359e7a2ccc0f11a80161ccdb5d87796d67386500e25d29a86db2be223` (compact content sha256 `9ab7ea8270a6ce6b1f1d25cb57797bc050bcdc153ffd3fab34301c0c26d080ad`); v79 artifact absent (expected).
- Frontier v78: cursor `discovered_id_count` 1661, `top_rank_covered` 1975, next batch 1976–2000, `rank_frontier_exhausted` false; source `https://api.coinpaprika.com/v1/coins`, 63,075 total / 12,438 ranked (rank ≥ 1) at this retrieval; window 1951–1975 fully populated (25/25), 18 net-new, 7 duplicates (`ami-avax-meme-index` rank 1956, `albt-allianceblock` rank 1959, `sip-space-sip` rank 1964, `chai-chaisavings` rank 1966, `sph-spheroid-universe` rank 1967, `wepeople-constitutiondao-wormhole` rank 1974, `dogebase-doge-base` rank 1975), 0 symbol collisions.
- Tests: **18 passed** at activation 3734; grid manifest 324 cells / `config_sha256 55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`. Not re-run at 3758 (no code/test/config change).

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 1975 (no tight polling; cooldown until ≈2026-12-11T19:14:14Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
