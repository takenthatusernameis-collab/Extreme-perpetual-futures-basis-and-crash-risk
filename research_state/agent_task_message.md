# Agent task message (EBCR-001) — activation 3895

## Read first (required)
- `research_state/agent_handoff.md` — activation 3894 completion record appended (2026-12-17T03:26:55Z). See also `research_state/agent_task_message.md` (activation 3894, prior task).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v91 at 2026-12-17T03:26:55.135807Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v92 (ranks 2301–2325) is NOT actionable before ≈2026-12-17T06:56:55Z**.
- If `date -u` is **at/after** ≈2026-12-17T06:56:55Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-17T06:56:55Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.

## Cheap check (only something to run if not yet due)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state apart from handoff/task-message updates, if uncommitted
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v91.json   # expect 600e4320ddda25746bb92091aeef2dfa2e35e8a1e53688c0bd0982b9615a4ff9
ls research_state/universe_frontier_advance_v92.json         # expect absent before execution
ls scripts/advance_frontier_v92.py                           # expect absent before execution (create only on execution)
```

## Objective (activation 3895), priority order
- **(a) Frontier advance v92 — ranks 2301–2325** — ONLY if now ≥ ≈2026-12-17T06:56:55Z. Follow the v91 procedure (`scripts/advance_frontier_v91.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v91 observed-id union = 1921 known ids), write `research_state/universe_frontier_advance_v92.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V92`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (not hard-coded to 3895 if a later activation executes). Cursor → `discovered_id_count`, `top_rank_covered` 2325, next batch 2326–2350. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (12,718 at v91).
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v91; candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 3854 (and at v90/v91 delivery); re-run only when a deliverable is produced or code/test/config changes.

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

## Verified baseline (activation 3894, 2026-12-17T03:26:55Z)
- Clock: v91 delivered (activation 3894); v92 gate ≈2026-12-17T06:56:55Z.
- State: config `753d9357…`; `git status` clean before handoff/task-message update; `git diff --check` exit 0; frontier v91 sha256 `600e4320ddda25746bb92091aeef2dfa2e35e8a1e53688c0bd0982b9615a4ff9`, response_sha256 `198865d23f54ff9f9293f3c616ad13169ff5ece940b65de03482f53b69034797`, ranked_items 12718; v91 cursor `discovered_id_count` 1921 / `top_rank_covered` 2300 / next batch 2301–2325 / `rank_frontier_exhausted` false (re-read from the artifact); v92 artifact and `scripts/advance_frontier_v92.py` absent (expected).
- Full gates not re-run at activation 3894 per v1.1 addendum (no code/test/config/frontier change beyond v91 delivery itself); last verified at activation 3854: 324 cells / 18 passed (v91 delivery at 3894 recorded 324 cells / 18 passed).
- Activation 3894 completion record appended to `research_state/agent_handoff.md`.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 2300 (no tight polling; cooldown until ≈2026-12-17T06:56:55Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,059 at v89, 12,711 at v90, 12,718 at v91); v83 file-hash discrepancy (committed `d8a0bb7c…` vs baseline `97ecea33…` recorded at activation 3796) remains flagged for reconciliation without editing the frozen artifact.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
