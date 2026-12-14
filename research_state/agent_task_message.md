# Agent task message (EBCR-001) — activation 3827

## Read first (required)
- `research_state/agent_handoff.md` — activation 3826 completion record appended (2026-12-14T05:56:07Z). See also `research_state/agent_task_message.md` (activation 3826, prior task).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v85 at 2026-12-14T05:56:07.102937Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v86 (ranks 2151–2175) is NOT actionable before ≈2026-12-14T09:26:07Z**.
- If `date -u` is **at/after** ≈2026-12-14T09:26:07Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** 2026-12-14T09:26:07Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.

## Cheap check (only something to run if not yet due)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state apart from handoff/task-message updates, if uncommitted
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v85.json   # expect 5850d7ceb0278768c65531b7ccef8fb982ea9d61ef16f5bdd09fa0b990e555a2
ls research_state/universe_frontier_advance_v86.json         # expect absent before execution
ls scripts/advance_frontier_v86.py                             # expect absent before execution (create only on execution)
```

## Objective (activation 3827), priority order
- **(a) Frontier advance v86 — ranks 2151–2175** — ONLY if now ≥ ≈2026-12-14T09:26:07Z. Follow the v85 procedure (`scripts/advance_frontier_v85.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v85 observed-id union = 1808 known ids), write `research_state/universe_frontier_advance_v86.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V86`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (not hard-coded to 3827 if a later activation executes). Cursor → `discovered_id_count`, `top_rank_covered` 2175, next batch 2176–2200. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v85; candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 3806; re-run only when a deliverable is produced or code/test/config changes.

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

## Verified baseline (activation 3826, 2026-12-14T05:56:07.102937Z)
- Clock: v85 delivered (activation 3826); v86 gate ≈2026-12-14T09:26:07Z (v85 retrieval 2026-12-14T05:56:07Z; cooldown ≈3.5 h).
- State: config `753d9357…`; git status clean before handoff/task-message update; git diff --check exit 0; frontier v85 sha256 observed `5850d7ceb0278768c65531b7ccef8fb982ea9d61ef16f5bdd09fa0b990e555a2`; v86 artifact and `scripts/advance_frontier_v86.py` absent (expected).
- Frontier v85: cursor `discovered_id_count` 1808, `top_rank_covered` 2150, next batch 2151–2175, `rank_frontier_exhausted` false; source `https://api.coinpaprika.com/v1/coins`, 63,080 total / 11,199 ranked (rank ≥ 1) at this retrieval; window 2126–2150 fully populated 25/25; net_new_candidates 18; duplicates_skipped_count 7; symbol_collisions 0.
- New v85 candidates (18): okane-okane (2126), wombat-wombat (2127), roya-royale (2128), myth-mythos (2130), trd-triad (2131), rem1-real-estate-metaverse (2132), sqr-magic-square (2135), sup-superfluid (2136), coar-chinese-oil-asset-reserve (2139), bork-bork-SOL (2140), peanut-1-tiktok-squirrel (2141), bob-bitcoin-bob (2143), gnft-gnft (2144), hqx-hoqu (2145), stt-statter-network (2146), ant-aragon (2148), usacoin-usacoin (2149), bg-beast-games (2150). Duplicates skipped (7): bank-lorenzo-protocol (2129), long-belong-1 (2133), lky-luckycoin (2134), rez-renzo (2137), hemi-hemi (2138), grnd-superwalk (2142), buzz-hive-ai (2147).
- Artifact `research_state/universe_frontier_advance_v85.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V85`, status `rank_unverified_discovery_only`, task_activation 3826; response_sha256 `151965e7590c57b61a8b28cac0fecf3339268f9e2b020a2bc885b3efaf5fd4a9`; artifact file sha256 `5850d7ceb0278768c65531b7ccef8fb982ea9d61ef16f5bdd09fa0b990e555a2`.
- Required checks passed: grid manifest 324 cells / config_sha256 `55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`; `.venv/bin/python -m pytest -q tests` 18 passed; `git diff --check` exit 0.
- State unchanged otherwise (no frozen edit). No commit unless explicitly asked.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 2150 (no tight polling; cooldown until ≈2026-12-14T09:26:07Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (11,192 at v84, 11,199 at v85); v83 file-hash discrepancy (committed `d8a0bb7c…` vs baseline `97ecea33…` recorded at activation 3796) remains flagged for reconciliation without editing the frozen artifact.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
EOF
echo done