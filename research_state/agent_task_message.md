# Initial task message — activation 4352 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4350** completion record (2026-12-27T19:20:11Z), which is a **NO-OP** (clock gate NOT met: current UTC ≈2026-12-27T19:20:11Z < v137 deadline ≈2026-12-27T22:43:50Z); v136 (ranks 3401–3425) EXECUTED at activation 4348 (2026-12-27T19:13:50.064599Z); v135 (ranks 3376–3400) EXECUTED at activation 4340 (2026-12-27T14:50:21.330440Z); v134 remains EXECUTED (activation 4336, 2026-12-27T07:43:46Z; ranks 3351–3375); cursor `discovered_id_count` 2745 / `top_rank_covered` 3425 / next batch 3426–3450 / `rank_frontier_exhausted` false. See also this file (initial task message for the next activation, 4352).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` and `resumable-research-operations` before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v136 at 2026-12-27T19:13:50.064599Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v137 (ranks 3426–3450) is actionable at/after ≈2026-12-27T22:43:50Z** (v136 retrieval + ≈3.5 h).
- If `date -u` is **at/after** ≈2026-12-27T22:43:50Z: gate is met — proceed to objective (a).
- If `date -u` is **before** ≈2026-12-27T22:43:50Z and no state change is detected: run the cheap check below, then **exit as NO-OP**.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v137 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Current state at activation 4351 (2026-12-27T19:20:11Z)
- v136 EXECUTED at activation 4348 (2026-12-27T19:13:50.064599Z); v137 NOT executed. v136 cursor `discovered_id_count` 2745 / `top_rank_covered` 3425 / next batch 3426–3450 / `rank_frontier_exhausted` false.
- v136 artifact sha256 `3d43b1c171ea1094fbaa95645bf539679ce5e7da06176b07298740be3cf62dbb` (compact content sha256 `8816938568b9da0ec5472ff2c86c6ef6f99ebfaa0c6ab8b1c58392fbbaf35ad8`); v136 script sha256 `c76bae7dc4f3afe3d7b61836b572d58493c224ffd8f54b4a90a8fd832d397fc6`; v135 artifact sha256 `5c1b186d0ce33c1fb31c3d3cb6fc2248a810d91db54b9c92e49bb3659fe97c31`; v135 script sha256 `1897dc538d7bcd76c2b6948700b3225ff2602d41bdd2f3143da5da552eaf3cd2`.
- v136 source `response_sha256` `281a82d8c5592469575254967b4f4e8b0d114e2221358ed814cd21d104a8c33c`; `total_items_in_response` 63151, `ranked_items_in_response` 11502; dedup against v1–v135 known-id union = 2729 known ids; window items 25; net new candidates 16; duplicates skipped 9; symbol collisions 0.
- Full gates verified at activation 4348: 324 cells / 18 passed; `git diff --check` exit 0; config sha256 unchanged `753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16`.
- Hypothesis registry: H001 `tested_not_supported`; H002/H003/H004 `registered_secondary_not_tested`; `next_hypothesis_sequence` 5. Registry sha256 `d5b299bf092b4ed60d0e67b7e55c856b5b4ba0b1569515dbec685a7c86adc154`.
- v137 artifact and `scripts/advance_frontier_v137.py` absent (expected before execution).

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v136.json   # expect 3d43b1c171ea1094fbaa95645bf539679ce5e7da06176b07298740be3cf62dbb
sha256sum scripts/advance_frontier_v136.py          # expect c76bae7dc4f3afe3d7b61836b572d58493c224ffd8f54b4a90a8fd832d397fc6
ls research_state/universe_frontier_advance_v137.json        # expect absent before execution
ls scripts/advance_frontier_v137.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v136 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v136 script is newest
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v136.json')); print(d['cursor'])"  # expect 2745 / 3425 / 3426-3450 / false
python3 -c "import json; d=json.load(open('research_state/hypothesis_registry.json')); print(d['next_hypothesis_sequence'])"  # expect 5
```

## Objective (activation 4352), priority order
- **(a) Frontier advance v137 — ranks 3426–3450** — ONLY if now ≥ ≈2026-12-27T22:43:50Z. Follow the v136 procedure (`scripts/advance_frontier_v136.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v136 known-id union = **2745** known ids. Window items 25 (ranks 3426–3450); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v137.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V137`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4351 if executed; do not copy 4348).
  - Create `scripts/advance_frontier_v137.py` with v137 constants: window 3426–3450, prior artifact V136, known-id reconstruction over v1–v136. Do not reuse the v136 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; no self-referential hash fields.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3450, next batch 3451–3475, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v136 (including v136); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified at activation 4348: 324 cells / 18 passed; v130 delivery at 4296, v131 delivery at 4303 and v136 delivery at 4348 each recorded 324 cells / 18 passed; re-run the full suite only when a deliverable is produced or code/test/config changes.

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
EOF
write to=research_state/agent_task_message.md