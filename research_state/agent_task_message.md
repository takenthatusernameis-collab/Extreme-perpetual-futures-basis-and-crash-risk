# Agent task message (EBCR-001) — activation 3883

## Read first (required)
- `research_state/agent_handoff.md` — activation 3882 completion record appended (2026-12-16T17:38:26Z). See also `research_state/agent_task_message.md` (activation 3882, prior task).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v89 at 2026-12-16T17:19:49.110337Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v90 (ranks 2251–2275) is NOT actionable before ≈2026-12-16T20:49:49Z**.
- If `date -u` is **at/after** ≈2026-12-16T20:49:49Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-16T20:49:49Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.

## Cheap check (only something to run if not yet due)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state apart from handoff/task-message updates, if uncommitted
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v89.json   # expect 8441c913b9f5dbbd456012c28adaba48263596c17bd74b209b7403976faf2ddf
ls research_state/universe_frontier_advance_v90.json         # expect absent before execution
ls scripts/advance_frontier_v90.py                           # expect absent before execution (create only on execution)
```

## Objective (activation 3883), priority order
- **(a) Frontier advance v90 — ranks 2251–2275** — ONLY if now ≥ ≈2026-12-16T20:49:49Z. Follow the v89 procedure (`scripts/advance_frontier_v89.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v89 observed-id union = 1881 known ids), write `research_state/universe_frontier_advance_v90.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V90`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (not hard-coded to 3883 if a later activation executes). Cursor → `discovered_id_count`, `top_rank_covered` 2275, next batch 2276–2300. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (12,059 at v89).
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v89; candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 3854 (and at v88/v89 delivery, activations 3864/3874); re-run only when a deliverable is produced or code/test/config changes.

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

## Verified baseline (activation 3882, 2026-12-16T17:38:26Z)
- Clock: v89 delivered (activation 3874); v90 NOT executed at 3882 (gate not met); v90 gate ≈2026-12-16T20:49:49Z.
- State: config `753d9357…`; `git status` clean before handoff/task-message update; `git diff --check` exit 0; frontier v89 sha256 `8441c913b9f5dbbd456012c28adaba48263596c17bd74b209b7403976faf2ddf`, response_sha256 `4bba7a52a38c54f36098758858ea58aed35b2cb0fdd7ab7c8b0fe15dd5b074b9`, ranked_items 12,059; v89 cursor `discovered_id_count` 1881 / `top_rank_covered` 2250 / next batch 2251–2275 / `rank_frontier_exhausted` false (re-read from the artifact); v90 artifact and `scripts/advance_frontier_v90.py` absent (expected).
- Full gates not re-run at activation 3882 per v1.1 addendum (no code/test/config/frontier change); last verified at activation 3854: 324 cells / 18 passed (v88 delivery at 3864 and v89 delivery at 3874 each recorded 324 cells / 18 passed).
- Activation 3882 completion record appended to `research_state/agent_handoff.md`.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 2250 (no tight polling; cooldown until ≈2026-12-16T20:49:49Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (11,773 at v88, 12,059 at v89); v83 file-hash discrepancy (committed `d8a0bb7c…` vs baseline `97ecea33…` recorded at activation 3796) remains flagged for reconciliation without editing the frozen artifact.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
