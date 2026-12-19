# Agent task message (EBCR-001) — activation 4025

## Read first (required)
- `research_state/agent_handoff.md` — activation 4024 completion record appended (2026-12-19T14:41:22Z). See also `research_state/agent_task_message.md` (activation 4024, prior task).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v102 at 2026-12-19T14:38:52.846342Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v103 (ranks 2576–2600) is actionable at/after ≈2026-12-19T18:08:52Z.**
- At activation 4024 the gate was NOT met (current UTC 14:41:22Z; ~3 h 27 m remaining), so v103 was NOT executed and no CoinPaprika probe was performed. No new retrieval has occurred since; if `date -u` is **at/after** ≈2026-12-19T18:08:52Z the gate is met — proceed to objective (a).
- If `date -u` is **before** ≈2026-12-19T18:08:52Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v103 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state apart from handoff/task-message updates, if uncommitted
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v102.json  # expect 409c8a29718376efe4e3a4b40000dcd7246873bfeab796fbdb08edf060e7a8b7
ls research_state/universe_frontier_advance_v103.json        # expect absent before execution
ls scripts/advance_frontier_v103.py                          # expect absent before execution (create only on execution)
```

## Objective (activation 4025), priority order
- **(a) Frontier advance v103 — ranks 2576–2600** — ONLY if now ≥ ≈2026-12-19T18:08:52Z. Follow the v102 procedure (`scripts/advance_frontier_v102.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v102 observed-id union = 2137 known ids), write `research_state/universe_frontier_advance_v103.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V103`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (not hard-coded to 4025 if a later activation executes). Cursor → `discovered_id_count`, `top_rank_covered` 2600, next batch 2601–2625. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (12,596 at v102; counts vary per retrieval).
- Create `scripts/advance_frontier_v103.py` (new script with v103 constants: window 2576–2600, prior artifact V102, known-id reconstruction over v1–v102). Do not reuse the v102 script's hardcoded v102 output path or activation number.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available. The v83 file-hash discrepancy is already resolved (activation 3994, `research_state/v83_hash_reconciliation_v1.json`); do not re-litigate it unless new evidence appears.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v102 (including v102); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 4022 (deliverable produced); re-run the full suite only when a deliverable is produced or code/test/config changes.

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

## Verified baseline (activation 4024, 2026-12-19T14:41:22Z)
- Clock: v102 delivered (activation 4022, 2026-12-19T14:38:37Z); v103 actionable at ≈2026-12-19T18:08:52Z. At activation 4024 the gate was NOT met (current UTC 14:41:22Z; ~3 h 27 m remaining), so v103 was NOT executed and no CoinPaprika probe was performed.
- State: config `753d9357…`; `git status` clean before handoff/task-message updates; `git diff --check` exit 0; frontier v101 sha256 `a003a37e31bc47da1a7330daeb38e92ae57e60893dbe4a76dded57cffe9c5488`; frontier v102 file sha256 `409c8a29718376efe4e3a4b40000dcd7246873bfeab796fbdb08edf060e7a8b7`, v102 script sha256 `e2e0196ab2e9ed696e4aabbcef11038fda8003c514109e42d7beea9420e11ef3`, v102 response_sha256 `bcedcf2676c58846a8e2b158eb369d86d73c2e96f245f34650e110448173a440`, `total_items_in_response` 63121, `ranked_items_in_response` 12596, known ids 2137, window items 25, net new 18, duplicates 7, symbol collisions 0; v102 cursor `discovered_id_count` 2137 / `top_rank_covered` 2575 / next batch 2576–2600 / `rank_frontier_exhausted` false; v103 artifact and `scripts/advance_frontier_v103.py` absent (expected). v102 is the newest frontier artifact/script version.
- Full gates at activation 4022 (deliverable produced): manifest 324 cells / config_sha256 `55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`; pytest 18 passed; `git diff --check` exit 0. No frozen edit, no frontier artifact prior to v102, no commit. Do not commit unless explicitly asked.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 2575 (no tight polling; v103 gate ≈2026-12-19T18:08:52Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,093 at v100, 12,587 at v101, 12,596 at v102); v83 file-hash discrepancy RESOLVED at activation 3994 (see `research_state/v83_hash_reconciliation_v1.json`, sha256 `8c0dcfb8…`; on-disk `d8a0bb7c…` vs serialization `97ecea33…`; no frozen edits).

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
