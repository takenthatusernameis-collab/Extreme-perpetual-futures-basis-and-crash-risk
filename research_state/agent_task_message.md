# Initial task message — activation 4303 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4302** completion record (2026-12-26T06:54:00Z), classified NO-OP (clock gate not met); the operator also requested the handoff/task-message update. See this file (initial task message for activation 4303).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` and `resumable-research-operations` before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v130 at 2026-12-26T06:42:40.654573Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v131 (ranks 3276–3300) is actionable at/after ≈2026-12-26T10:12:40Z.**
- If `date -u` is **at/after** ≈2026-12-26T10:12:40Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-26T10:12:40Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no durable_state_upkeep artifact, no manifest regeneration, no pytest rerun, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v131 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Current state at activation 4302 (2026-12-26T06:53:44Z)
- Activation 4302 classified NO-OP (clock gate not met); no new artifact. State unchanged from activation 4301, except the operator-requested handoff/task-message update.
- v130 EXECUTED at activation 4296; v131 not executed. v130 cursor `discovered_id_count` 2647 / `top_rank_covered` 3275 / next batch 3276–3300 / `rank_frontier_exhausted` false (re-read from the artifact).
- v130 artifact sha256 `462eee04938231a31ec9412c774229cb0923f824a1850130d9c1be1f3faf96a3`; script sha256 `759a8a3d4eec97ed399169297a3175fceba24fc205f7ffcc12ec661b10245994`; compact content sha256 `1129b0f02e169506dcfca12a16a14c258bc757bb603203a05fc79700cacad8d0`.
- v130 retrieved at 2026-12-26T06:42:40.654573Z; `response_sha256` `9ef0fc476fb60aff17fe3a4469fe71b51ff0d6f4c6098b74793300add04bdec8`; `total_items_in_response` 63151; `ranked_items_in_response` 11830.
- Latest completed workflow run in `research_state/workflow_run_diagnostics.jsonl` is run 51872181360 at 2026-12-26T00:39:54Z (captured 06:40:01Z, head_sha 026a3e4e), before the v130 retrieval; no new source event after v130. This supersedes the 4301 record's statement that run 51845859579 was latest.
- Full gates verified at activation 4287: 324 cells / 18 passed (manifest config_sha256 `55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`). v130 delivery at activation 4296 also recorded 324 cells / 18 passed.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v130.json   # expect 462eee04938231a31ec9412c774229cb0923f824a1850130d9c1be1f3faf96a3
sha256sum scripts/advance_frontier_v130.py   # expect 759a8a3d4eec97ed399169297a3175fceba24fc205f7ffcc12ec661b10245994
ls research_state/universe_frontier_advance_v131.json        # expect absent before execution
ls scripts/advance_frontier_v131.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v130 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v130 script is newest
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v130.json')); print(d['cursor'])"  # expect 2647 / 3275 / 3276-3300 / false
```

## Objective (activation 4303), priority order
- **(a) Frontier advance v131 — ranks 3276–3300** — ONLY if now ≥ ≈2026-12-26T10:12:40Z. Follow the v130 procedure (`scripts/advance_frontier_v130.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response` (11830 at v130; counts vary per retrieval).
  - Dedup against the reconstructed v1–v130 known-id union = **2647** known ids. Window items 25 (ranks 3276–3300); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v131.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V131`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4303 if executed; do not copy 4296/4298/4300/4301/4302).
  - Create `scripts/advance_frontier_v131.py` with v131 constants: window 3276–3300, prior artifact V130, known-id reconstruction over v1–v130. Do not reuse the v130 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; do not store self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count`, `top_rank_covered` 3300, next batch 3301–3325, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v130 (including v130); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified at activation 4287: 324 cells / 18 passed; v130 delivery at 4296 also recorded 324 cells / 18 passed; re-run the full suite only when a deliverable is produced or code/test/config changes.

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
.venv/bin/python -m pytest -q tests                                                # expect 18 passed
git diff --check
```
Recreate `.venv` if absent (`python3 -m venv .venv && .venv/bin/python -m pip install -q pytest`; it is gitignored).

## Reporting
Report only verified findings. Do not commit unless explicitly asked.