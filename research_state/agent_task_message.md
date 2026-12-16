# Agent task message (EBCR-001) — activation 3871

## Read first (required)
- `research_state/agent_handoff.md` — activation 3870 completion record appended at tail (2026-12-16T06:24:12Z). See also `research_state/agent_task_message.md` (activation 3870, prior task).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v88 at 2026-12-16T06:16:23.044711Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v89 (ranks 2226–2250) is NOT actionable before ≈2026-12-16T09:46:23Z**.
- If `date -u` is **at/after** ≈2026-12-16T09:46:23Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-16T09:46:23Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.

## Cheap check (only something to run if not yet due)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state apart from handoff/task-message updates for activation 3870, if uncommitted
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v88.json   # expect 5c427d5d8edcf3f46fa9e4a1f6052f134d62b4d56dc638d041d138039bf15c38
ls research_state/universe_frontier_advance_v89.json         # expect absent before execution
ls scripts/advance_frontier_v89.py                             # expect absent before execution (create only on execution)
```

## Objective (activation 3871), priority order
- **(a) Frontier advance v89 — ranks 2226–2250** — ONLY if now ≥ ≈2026-12-16T09:46:23Z. Follow the v88 procedure (`scripts/advance_frontier_v88.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v88 observed-id union = 1864 known ids), write `research_state/universe_frontier_advance_v89.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V89`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (not hard-coded to 3871 if a later activation executes). Cursor → `discovered_id_count`, `top_rank_covered` 2250, next batch 2251–2275. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (11,773 at v88).
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v88; candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 3854 (and at v88 delivery, activation 3864); re-run only when a deliverable is produced or code/test/config changes.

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

## Verified baseline (activation 3870, 2026-12-16T06:24:12Z)
- Clock: v88 delivered (activation 3864); v89 NOT executed at 3870 (gate not met, ~3 h 22 m remaining at check); v89 gate ≈2026-12-16T09:46:23Z.
- State: config `753d9357…`; git status clean before handoff/task-message update; git diff --check exit 0; frontier v88 file sha256 `5c427d5d8edcf3f46fa9e4a1f6052f134d62b4d56dc638d041d138039bf15c38`, response_sha256 `470c5e0f324f62a926c6fd03cc5cd9090f58653c8fd0ccb6600944233f32fa9c`, ranked_items 11,773; v88 cursor `discovered_id_count` 1864 / `top_rank_covered` 2225 / next batch 2226–2250; v89 artifact and `scripts/advance_frontier_v89.py` absent (expected).
- Full gates not re-run at activation 3870 per v1.1 addendum (no code/test/config/frontier change); last verified at activation 3854: 324 cells / 18 passed (v88 delivery at 3864 also recorded 324 cells / 18 passed).

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 2225 (no tight polling; cooldown until ≈2026-12-16T09:46:23Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,204 at v87, 11,773 at v88); v83 file-hash discrepancy (committed `d8a0bb7c…` vs baseline `97ecea33…` recorded at activation 3796) remains flagged for reconciliation without editing the frozen artifact.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
