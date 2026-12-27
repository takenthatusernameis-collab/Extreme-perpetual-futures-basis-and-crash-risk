# Initial task message — activation 4338 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4337** completion record (2026-12-27T07:44:24Z), classified NO-OP (v135 clock gate not met); v134 remains EXECUTED (activation 4336, 2026-12-27T07:43:46Z; ranks 3351–3375); `discovered_id_count` 2715 / `top_rank_covered` 3375 / next batch 3376–3400 / `rank_frontier_exhausted` false. See also this file (initial task message for the next activation, 4338).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` and `resumable-research-operations` before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v134 at 2026-12-27T07:43:46.008707Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v135 (ranks 3376–3400) is actionable at/after ≈2026-12-27T11:13:46Z.**
- If `date -u` is **at/after** ≈2026-12-27T11:13:46Z: gate is met — proceed to objective (a).
- If `date -u` is **before** ≈2026-12-27T11:13:46Z and no state change is detected: run the cheap check below, then **exit as NO-OP**.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v135 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Current state at activation 4337 (2026-12-27T07:44:24Z)
- v134 EXECUTED at activation 4336 (2026-12-27T07:43:46Z); v135 NOT executed. v134 cursor `discovered_id_count` 2715 / `top_rank_covered` 3375 / next batch 3376–3400 / `rank_frontier_exhausted` false.
- v134 artifact sha256 `63f480bea6aab6992a408609aac1a9fee89c269095d62537987be5b7198ba9b1`; script sha256 `95cff7b32db0cb5167420ac74043e24ab1b626d30475477483200c3137ddb4fe`; compact content sha256 `3271f10715973d46fcf9a297744e5a1a7171ad23c95291243f249404a3d6938f`.
- Full gates verified at activation 4336: 324 cells / 18 passed.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v134.json   # expect 63f480bea6aab6992a408609aac1a9fee89c269095d62537987be5b7198ba9b1
sha256sum scripts/advance_frontier_v134.py   # expect 95cff7b32db0cb5167420ac74043e24ab1b626d30475477483200c3137ddb4fe
ls research_state/universe_frontier_advance_v135.json        # expect absent before execution
ls scripts/advance_frontier_v135.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v134 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v134 script is newest
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v134.json')); print(d['cursor'])"  # expect 2715 / 3375 / 3376-3400 / false
```

## Objective (activation 4338), priority order
- **(a) Frontier advance v135 — ranks 3376–3400** — ONLY if now ≥ ≈2026-12-27T11:13:46Z. Follow the v134 procedure (`scripts/advance_frontier_v134.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v134 known-id union = **2715** known ids. Window items 25 (ranks 3376–3400); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v135.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V135`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4338 if executed).
  - Create `scripts/advance_frontier_v135.py` with v135 constants: window 3376–3400, prior artifact V134, known-id reconstruction over v1–v134. Do not reuse the v134 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the exact on-disk file sha256 (payload including trailing newline) as well as compact content sha256. Record on-disk file hash externally in the handoff; no self-referential hash fields.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3400, next batch 3401–3425, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v134 (including v134); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified at activation 4336: 324 cells / 18 passed; re-run the full suite only when a deliverable is produced or code/test/config changes.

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