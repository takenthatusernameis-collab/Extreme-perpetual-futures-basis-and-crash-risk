# Initial task message — activation 4348 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4347** completion record (2026-12-27T15:08:27Z), a **NO-OP** per v1.1 addendum (clock gate for frontier advance v136 not met); frontier advance **v135 (ranks 3376–3400) EXECUTED** at activation 4340 (2026-12-27T14:50:21.330440Z); v134 remains EXECUTED (activation 4336, 2026-12-27T07:43:46Z; ranks 3351–3375); cursor `discovered_id_count` 2729 / `top_rank_covered` 3400 / next batch 3401–3425 / `rank_frontier_exhausted` false. See also this file (initial task message for the next activation, 4349).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` and `resumable-research-operations` before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v135 at 2026-12-27T14:50:21.330440Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v136 (ranks 3401–3425) is actionable at/after ≈2026-12-27T18:20:21Z** (v135 retrieval + ≈3.5 h).
- If `date -u` is **at/after** ≈2026-12-27T18:20:21Z: gate is met — proceed to objective (a).
- If `date -u` is **before** ≈2026-12-27T18:20:21Z and no state change is detected: run the cheap check below, then **exit as NO-OP**.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v136 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Current state at activation 4347 (2026-12-27T15:08:27Z)
- v135 EXECUTED at activation 4340 (2026-12-27T14:50:21.330440Z); v136 NOT executed. v135 cursor `discovered_id_count` 2729 / `top_rank_covered` 3400 / next batch 3401–3425 / `rank_frontier_exhausted` false.
- v135 artifact sha256 `5c1b186d0ce33c1fb31c3d3cb6fc2248a810d91db54b9c92e49bb3659fe97c31` (compact content sha256 `9839607c4f3309ba7d0efb6035d98a4f16267ca6ee03a63faa95c8acae14d678`); v135 script sha256 `1897dc538d7bcd76c2b6948700b3225ff2602d41bdd2f3143da5da552eaf3cd2`; source `response_sha256` `1755bd20cbbe5432ee16b74c91ce9b67fe43081f32c560cb3afdd7c392159174`; `ranked_items_in_response` 11348.
- Full gates verified at activation 4340: 324 cells / 18 passed.
- Activation 4347 was a NO-OP (current UTC 2026-12-27T15:08:27Z < v136 gate ≈2026-12-27T18:20:21Z); no v136 artifact/script was created.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v135.json   # expect 5c1b186d0ce33c1fb31c3d3cb6fc2248a810d91db54b9c92e49bb3659fe97c31
sha256sum scripts/advance_frontier_v135.py          # expect 1897dc538d7bcd76c2b6948700b3225ff2602d41bdd2f3143da5da552eaf3cd2
ls research_state/universe_frontier_advance_v136.json        # expect absent before execution
ls scripts/advance_frontier_v136.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v135 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v135 script is newest
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v135.json')); print(d['cursor'])"  # expect 2729 / 3400 / 3401-3425 / false
```

## Objective (activation 4348), priority order
- **(a) Frontier advance v136 — ranks 3401–3425** — ONLY if now ≥ ≈2026-12-27T18:20:21Z. Follow the v135 procedure (`scripts/advance_frontier_v135.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v135 known-id union = **2729** known ids. Window items 25 (ranks 3401–3425); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v136.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V136`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4348 if executed; do not copy 4340/4341/4342/4343/4344/4345/4346/4347).
  - Create `scripts/advance_frontier_v136.py` with v136 constants: window 3401–3425, prior artifact V135, known-id reconstruction over v1–v135. Do not reuse the v135 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the exact on-disk file sha256 (payload including trailing newline) as well as compact content sha256. Record on-disk file hash externally in the handoff; no self-referential hash fields.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3425, next batch 3426–3450, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v135 (including v135); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified at activation 4340: 324 cells / 18 passed; re-run the full suite only when a deliverable is produced or code/test/config changes.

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
