# Initial task message — activation 4325 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4324** completion record (2026-12-26T22:21:11Z), v134 **NOT executed** (NO-OP, clock gate not met); v133 remains EXECUTED (ranks 3326–3350); `discovered_id_count` 2698 / `top_rank_covered` 3350 / next batch 3351–3375. See also this file (initial task message for the next activation, 4325).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` and `resumable-research-operations` before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v133 at 2026-12-26T22:15:49.078840Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v134 (ranks 3351–3375) is actionable at/after ≈2026-12-27T01:45:49Z.**
- If `date -u` is **at/after** ≈2026-12-27T01:45:49Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-27T01:45:49Z and no state change is detected: run the cheap check below, then **exit as NO-OP**.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v134 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Current state at activation 4324 (2026-12-26T22:21:11Z)
- v133 EXECUTED at activation 4322 (2026-12-26T22:15:49Z); v134 NOT executed (activation 4324 NO-OP, gate not met). v133 cursor `discovered_id_count` 2698 / `top_rank_covered` 3350 / next batch 3351–3375 / `rank_frontier_exhausted` false.
- v133 artifact sha256 `9b4398ab618be930063d3cb9deaa779b0c5455c742dd81ed45339bf9a5229cdc`; script sha256 `821ccff755cb91181d3062eab8c8d11e6a89b787059eeb3d6b0c9e70580bcb07`; compact content sha256 `ae8c9e7fff5416d190fbfa79ef1439edbbdc79a8440ead9fedca9722942d7859`.
- v133 retrieved at 2026-12-26T22:15:49.078840Z; `response_sha256` `1fe21a372294c4e09edda89afdadef3e3e92b4ac38e32ad48e71fe687faf0492`; `total_items_in_response` 63151; `ranked_items_in_response` 11238.
- Full gates verified at activation 4322: 324 cells / 18 passed.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v133.json   # expect 9b4398ab618be930063d3cb9deaa779b0c5455c742dd81ed45339bf9a5229cdc
sha256sum scripts/advance_frontier_v133.py   # expect 821ccff755cb91181d3062eab8c8d11e6a89b787059eeb3d6b0c9e70580bcb07
ls research_state/universe_frontier_advance_v134.json        # expect absent before execution
ls scripts/advance_frontier_v134.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v133 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v133 script is newest
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v133.json')); print(d['cursor'])"  # expect 2698 / 3350 / 3351-3375 / false
```

## Objective (activation 4325), priority order
- **(a) Frontier advance v134 — ranks 3351–3375** — ONLY if now ≥ ≈2026-12-27T01:45:49Z. Follow the v133 procedure (`scripts/advance_frontier_v133.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v133 known-id union = **2698** known ids. Window items 25 (ranks 3351–3375); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v134.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V134`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4325 if executed).
  - Create `scripts/advance_frontier_v134.py` with v134 constants: window 3351–3375, prior artifact V133, known-id reconstruction over v1–v133. Do not reuse the v133 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the exact on-disk file sha256 (payload including trailing newline) as well as compact content sha256. Record on-disk file hash externally in handoff; no self-referential hash fields.
  - Cursor → `discovered_id_count`, `top_rank_covered` 3375, next batch 3376–3400, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v133 (including v133); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified at activation 4322: 324 cells / 18 passed; re-run the full suite only when a deliverable is produced or code/test/config changes.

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
echo done
