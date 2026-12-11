# Agent task message (EBCR-001) — activation 3723

## Read first (required)
- `research_state/agent_handoff.md` — read the **Activation 3722 completion record (2026-12-11T00:40:59Z)** directly below the top snapshot (top snapshot dated 3720 is stale and superseded by that record); prior NO-OP records follow below. See also `research_state/agent_task_message.md` (activation 3723, this file).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v77 at 2026-12-11T00:36:12Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v78 (ranks 1951–1975) is NOT actionable before ≈2026-12-11T04:06:12Z.**
- If `date -u` is **before** 2026-12-11T04:06:12Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll.

## Cheap check (only something to run if not yet due)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect only v77/handoff/task-message/script changes from 3722, otherwise clean
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v75.json   # expect e5abaef0aee453afcc4a23f39a2fff806d0a7972ecc3a9b7326ec2c0d138c06c
sha256sum research_state/universe_frontier_advance_v76.json   # expect 018530bff8f1f3a253bf3efb186b7932075053490b3b75925b7d0227e50a9717
sha256sum research_state/universe_frontier_advance_v77.json   # expect 97a5cd2146f396fccbf4bf2280d45306fb08d8647fca669959a2b703bd876349
```

## Objective (activation 3723), priority order
- **(a) Frontier advance v78 — ranks 1951–1975** — ONLY if now ≥ ≈2026-12-11T04:06:12Z. Follow the v77 procedure (`scripts/advance_frontier_v77.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v77 observed-id union = 1643 known ids), write `research_state/universe_frontier_advance_v78.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V78`, status `rank_unverified_discovery_only`, `task_activation` 3723. Cursor → `discovered_id_count`, `top_rank_covered` 1975, next batch 1976–2000. Record both hashes externally in the handoff (file sha256 via `sha256sum` and compact content sha256); do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (12,167 at v77).
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v77; candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 3722; re-run only when code/test/config changes.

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

## Verified baseline (activation 3722, 2026-12-11T00:40:59Z)
- Clock: v77 delivered (activation 3722); v78 gate ≈2026-12-11T04:06:12Z.
- State: config `753d9357…`; git diff --check exit 0; frontier v75 sha256 `e5abaef0aee453afcc4a23f39a2fff806d0a7972ecc3a9b7326ec2c0d138c06c`; frontier v76 sha256 `018530bff8f1f3a253bf3efb186b7932075053490b3b75925b7d0227e50a9717`; frontier v77 sha256 `97a5cd2146f396fccbf4bf2280d45306fb08d8647fca669959a2b703bd876349` (compact content sha256 `e213312bfc200d0da015995c61838b1dfe5c03e9cd77e967a14fed26afae197d`); v78 artifact absent (expected).
- Frontier v77: cursor `discovered_id_count` 1643, `top_rank_covered` 1950, next batch 1951–1975, `rank_frontier_exhausted` false; source `https://api.coinpaprika.com/v1/coins`, 63,058 total / 12,167 ranked (rank ≥ 1) at this retrieval; window 1926–1950 fully populated (25/25), 21 net-new, 4 duplicates (`bsty-globalboost-y` rank 1933, `biollm-biollm` rank 1934, `forky1-forky` rank 1935, `ant-ant` rank 1938), 0 symbol collisions.
- Tests: **18 passed** at activation 3722; grid manifest 324 cells / `config_sha256 55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`.
- Note: handoff tail retains a prior duplicate-numbered `3722` NO-OP record dated 2026-12-10T12:52:03Z; it is preserved untouched. The executing activation for v77 is the 3722 record dated 2026-12-11 near the top of the handoff.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 1950 (no tight polling; cooldown until ≈2026-12-11T04:06:12Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
