# Agent task message (EBCR-001) — activation 4163

## Read first (required)
- `research_state/agent_handoff.md` — activation 4162 completion record appended (2026-12-22T23:20:03Z; v117 NOT executed, NO-OP). See also `research_state/agent_task_message.md` (activation 4162, prior task).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v116 at 2026-12-22T23:12:36.120147Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v117 (ranks 2926–2950) is actionable at/after ≈2026-12-23T02:42:36Z.**
- If `date -u` is **at/after** ≈2026-12-23T02:42:36Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-23T02:42:36Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v117 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v116.json  # expect 10ca3651d07493d27abe1052384bcb437d9dfe0b038a40e63a5e9d582429473e
sha256sum scripts/advance_frontier_v116.py                  # expect 45cb311035d644fbf127f25792d6dd4e86a205794ff638c8c35c5fc6d748aaf0
ls research_state/universe_frontier_advance_v117.json        # expect absent before execution
ls scripts/advance_frontier_v117.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v116 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                     # confirm v116 script is newest
python3 scripts/generate_grid_manifest.py --output /tmp/basis-grid-manifest.json   # expect 324 cells, config_sha256 55caedf8… (non-gating sanity)
```

## Objective (activation 4163), priority order
- **(a) Frontier advance v117 — ranks 2926–2950** — ONLY if now ≥ ≈2026-12-23T02:42:36Z. Follow the v116 procedure (`scripts/advance_frontier_v116.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v116 observed-id union = 2406 known ids), write `research_state/universe_frontier_advance_v117.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V117`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (not hard-coded to 4163 if a later activation executes). Cursor → `discovered_id_count`, `top_rank_covered` 2950, next batch 2951–2975. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (12,346 at v116; counts vary per retrieval).
- Create `scripts/advance_frontier_v117.py` (new script with v117 constants: window 2926–2950, prior artifact V116, known-id reconstruction over v1–v116). Do not reuse the v116 script's hardcoded v116 output path or activation number.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v116 (including v116); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 4160; re-run the full suite only when a deliverable is produced or code/test/config changes.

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

## Verified baseline (activation 4162, 2026-12-22T23:20:03Z)
- Clock: v116 delivered (activation 4160, 2026-12-22T23:12:36Z); v117 actionable at ≈2026-12-23T02:42:36Z.
- Activation 4162 outcome: v117 **NOT executed**; clock gate checked first (NOT met). Current UTC 2026-12-22T23:20:03Z < v117 cooldown deadline ≈2026-12-23T02:42:36Z (v116 retrieval 2026-12-22T23:12:36.120147Z; cooldown ≈3.5 h). ~3 h 23 m remaining. No CoinPaprika probe performed for v117. No new admissible source or state change detected.
- Cheap checks verified: `date -u` = 2026-12-22T23:20:03Z; config sha256 `753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16` matches; `git status --short --untracked-files=all` clean (no output apart from this handoff/task-message update); `git diff --check` exit 0; frontier v116 file sha256 `10ca3651d07493d27abe1052384bcb437d9dfe0b038a40e63a5e9d582429473e` matches; v116 script sha256 `45cb311035d644fbf127f25792d6dd4e86a205794ff638c8c35c5fc6d748aaf0` matches; v116 cursor `discovered_id_count` 2406 / `top_rank_covered` 2925 / next batch 2926–2950 / `rank_frontier_exhausted` false; v117 artifact and `scripts/advance_frontier_v117.py` absent (expected). State unchanged. No frontier artifact, no commit.
- State: config `753d9357…`; `git status --short --untracked-files=all` clean apart from handoff/task-message updates; `git diff --check` exit 0; v116 artifact sha256 `10ca3651d07493d27abe1052384bcb437d9dfe0b038a40e63a5e9d582429473e`; v116 script sha256 `45cb311035d644fbf127f25792d6dd4e86a205794ff638c8c35c5fc6d748aaf0`; v116 confirmed newest. Hypothesis registry intact (H001 `tested_not_supported`, H002–H004 `registered_secondary_not_tested`, `next_hypothesis_sequence` 5); anchors preserved (0.24830545694889028 / 0.9485); integrated ledger n_rows 5010 / n_basis_obs 5346 / n_exclusions 336 (28 `basis_incomplete` + 308 `incomplete_forward_horizon`); cell ledger n_cells 324 all `ok`.
- Full gates verified at activation 4160: manifest 324 cells, config_sha256 `55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`; pytest 18 passed; `git diff --check` exit 0.
- If this message is executed by a later activation (not 4163), set `task_activation` to that executing activation and update the baseline/next-task fields accordingly; do not re-run v116 work already delivered. Do not re-run v117 once delivered.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 2925 (no tight polling; v117 gate ≈2026-12-23T02:42:36Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,587 at v101, 12,596 at v102, 12,443 at v103, 12,129 at v104, 11,530 at v105, 11,137 at v106, 11,144 at v107, 11,103 at v108, 11,142 at v109, 11,694 at v110, 12,344 at v111, 12,449 at v112, 12,330 at v113, 11,787 at v114, 11,816 at v115, 12,346 at v116); v83 file-hash discrepancy RESOLVED at activation 3994 (see `research_state/v83_hash_reconciliation_v1.json`, sha256 `8c0dcfb8…`; on-disk `d8a0bb7c…` vs serialization `97ecea33…`; no frozen edits); **v115 artifact hash discrepancy OPEN** — on-disk `ce9cc3bf…` vs activation-4151-recorded file hash `108148ba…`; script `adb74cd5…` matches; file tracked/committed with clean working tree; flagged for reconciliation without editing the artifact.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
