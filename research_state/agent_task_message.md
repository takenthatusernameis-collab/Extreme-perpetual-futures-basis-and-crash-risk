# Agent task message (EBCR-001) — activation 3995

## Read first (required)
- `research_state/agent_handoff.md` — activation 3994 completion record appended (2026-12-18T20:49:13Z). See also `research_state/agent_task_message.md` (activation 3994, prior task).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v99 at 2026-12-18T20:32:19.262459Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v100 (ranks 2501–2525) is actionable at/after ≈2026-12-19T00:02:19Z.**
- If `date -u` is **at/after** ≈2026-12-19T00:02:19Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-19T00:02:19Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v100 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state apart from handoff/task-message updates, if uncommitted
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v99.json  # expect 24ba7b5b6c912e388cd5c748edb4d4b9b5771145957eded631c1717e7c9954a7
ls research_state/universe_frontier_advance_v100.json        # expect absent before execution
ls scripts/advance_frontier_v100.py                          # expect absent before execution (create only on execution)
```

## Objective (activation 3995), priority order
- **(a) Frontier advance v100 — ranks 2501–2525** — ONLY if now ≥ ≈2026-12-19T00:02:19Z. Follow the v99 procedure (`scripts/advance_frontier_v99.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v99 observed-id union = 2082 known ids), write `research_state/universe_frontier_advance_v100.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V100`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (not hard-coded to 3995 if a later activation executes). Cursor → `discovered_id_count`, `top_rank_covered` 2525, next batch 2526–2550. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (11979 at v99; counts vary per retrieval).
- Create `scripts/advance_frontier_v100.py` (new script with v100 constants: window 2501–2525, prior artifact V99, known-id reconstruction over v1–v99). Do not reuse the v99 script's hardcoded v99 output path or activation number.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available. The v83 file-hash discrepancy is already resolved (activation 3994, `research_state/v83_hash_reconciliation_v1.json`); do not re-litigate it unless new evidence appears.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v99 (including v99); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 3994 (deliverable produced); re-run the full suite only when a deliverable is produced or code/test/config changes.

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

## Verified baseline (activation 3994, 2026-12-18T20:49:13Z)
- Clock: v99 delivered (activation 3987); v100 actionable at ≈2026-12-19T00:02:19Z.
- State: config `753d9357…`; `git status` clean apart from the new untracked `research_state/v83_hash_reconciliation_v1.json`; `git diff --check` exit 0; frontier v99 sha256 `24ba7b5b…`, response_sha256 `46baa102…`, ranked_items 11979; v99 cursor `discovered_id_count` 2082 / `top_rank_covered` 2500 / next batch 2501–2525 / `rank_frontier_exhausted` false; v100 artifact and `scripts/advance_frontier_v100.py` absent (expected).
- New: v83 file-hash discrepancy resolved by `research_state/v83_hash_reconciliation_v1.json` (sha256 `8c0dcfb8…`): on-disk bytes `d8a0bb7c…` = indent-2 JSON + trailing newline; baseline `97ecea33…` = indent-2 serialization without trailing newline; git blob `4eb8f14f…` worktree==HEAD; no frozen edits.
- Full gates at activation 3994 (deliverable produced): manifest 324 cells / config_sha256 `55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`; pytest 18 passed; `git diff --check` exit 0. No frozen edit, no frontier artifact, no commit. Do not commit unless explicitly asked.
- The operator explicitly requested this handoff/task-message update; the handoff records activation 3994 and this message is the initial task for 3995.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 2500 (no tight polling; v100 gate ≈2026-12-19T00:02:19Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,229 at v98, 11,979 at v99); v83 file-hash discrepancy RESOLVED at activation 3994 (see `research_state/v83_hash_reconciliation_v1.json`, sha256 `8c0dcfb8…`; on-disk `d8a0bb7c…` vs serialization `97ecea33…`; no frozen edits).

## Reporting
Report only verified findings. Do not commit unless explicitly asked.