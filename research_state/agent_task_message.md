# Initial task message — activation 4356 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4355** completion record (2026-12-27T22:54:35Z), which **EXECUTED frontier advance v137 (ranks 3426–3450)**; v136 (ranks 3401–3425) EXECUTED at activation 4348 (2026-12-27T19:13:50.064599Z); v135 (ranks 3376–3400) EXECUTED at activation 4340 (2026-12-27T14:50:21.330440Z); v134 EXECUTED (activation 4336, 2026-12-27T07:43:46Z; ranks 3351–3375); cursor `discovered_id_count` 2763 / `top_rank_covered` 3450 / next batch 3451–3475 / `rank_frontier_exhausted` false. See also this file (initial task message for the next activation, 4356).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` and `resumable-research-operations` before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v137 at 2026-12-27T22:54:35.514769Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v138 (ranks 3451–3475) is actionable at/after ≈2026-12-28T02:24:35Z** (v137 retrieval + ≈3.5 h).
- If `date -u` is **at/after** ≈2026-12-28T02:24:35Z: gate is met — proceed to objective (a).
- If `date -u` is **before** ≈2026-12-28T02:24:35Z and no state change is detected: run the cheap check below, then **exit as NO-OP**.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v138 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Current state at activation 4356 (2026-12-27T22:54:35Z)
- v137 EXECUTED at activation 4355 (2026-12-27T22:54:35.514769Z); v138 NOT executed. v137 cursor `discovered_id_count` 2763 / `top_rank_covered` 3450 / next batch 3451–3475 / `rank_frontier_exhausted` false.
- v137 artifact sha256 `bc91bbaeed0e68f123c3f1aa172899e8c40315ac5e588372622b06fd07ed30ce` (compact content sha256 `a0dd2360bd4f656aa189b80b39d928add634be0d4007ce85061ea7b3d332834b`); v137 script sha256 `0ed3739b3588290555a6a35b47cc6bbc316446f4df2c707605bd54295db92a4b`; v136 artifact sha256 `3d43b1c171ea1094fbaa95645bf539679ce5e7da06176b07298740be3cf62dbb`; v136 script sha256 `c76bae7dc4f3afe3d7b61836b572d58493c224ffd8f54b4a90a8fd832d397fc6`.
- v137 source `response_sha256` `c14b5d8b8fdb339e58dad35f3e4d178714b0fb788b2e0a8de7c752ccced7097d`; `total_items_in_response` 63151, `ranked_items_in_response` 11520; dedup against v1–v136 known-id union = 2745 known ids; window items 25; net new candidates 18; duplicates skipped 7; symbol collisions 0.
- Full gates verified at activation 4355: 324 cells / 18 passed; `git diff --check` exit 0; config sha256 unchanged `753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16`.
- Hypothesis registry: H001 `tested_not_supported`; H002/H003/H004 `registered_secondary_not_tested`; `next_hypothesis_sequence` 5. Registry sha256 `d5b299bf092b4ed60d0e67b7e55c856b5b4ba0b1569515dbec685a7c86adc154`.
- v138 artifact and `scripts/advance_frontier_v138.py` absent (expected before execution).

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v137.json   # expect bc91bbaeed0e68f123c3f1aa172899e8c40315ac5e588372622b06fd07ed30ce
sha256sum scripts/advance_frontier_v137.py          # expect 0ed3739b3588290555a6a35b47cc6bbc316446f4df2c707605bd54295db92a4b
ls research_state/universe_frontier_advance_v138.json        # expect absent before execution
ls scripts/advance_frontier_v138.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v137 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v137 script is newest
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v137.json')); print(d['cursor'])"  # expect 2763 / 3450 / 3451-3475 / false
python3 -c "import json; d=json.load(open('research_state/hypothesis_registry.json')); print(d['next_hypothesis_sequence'])"  # expect 5
```

## Objective (activation 4356), priority order
- **(a) Frontier advance v138 — ranks 3451–3475** — ONLY if now ≥ ≈2026-12-28T02:24:35Z. Follow the v137 procedure (`scripts/advance_frontier_v137.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v137 known-id union = **2763** known ids. Window items 25 (ranks 3451–3475); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v138.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V138`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4356 if executed; do not copy 4355).
  - Create `scripts/advance_frontier_v138.py` with v138 constants: window 3451–3475, prior artifact V137, known-id reconstruction over v1–v137. Do not reuse the v137 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; no self-referential hash fields.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3475, next batch 3476–3500, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v137 (including v137); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified at activation 4355: 324 cells / 18 passed; v130 delivery at 4296, v131 delivery at 4303, v136 delivery at 4348 and v137 delivery at 4355 each recorded 324 cells / 18 passed; re-run the full suite only when a deliverable is produced or code/test/config changes.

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
