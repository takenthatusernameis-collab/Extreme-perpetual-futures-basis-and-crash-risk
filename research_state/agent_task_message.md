# Initial task message — activation 4309 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4308** completion record (2026-12-26T13:56:56Z): v132 NOT executed, NO-OP (v131 delivered at 13:44:06Z).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` and `resumable-research-operations` before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v131 at 2026-12-26T13:44:06.075140Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v132 (ranks 3301–3325) is actionable at/after ≈2026-12-26T17:14:06Z.**
- If `date -u` is **at/after** ≈2026-12-26T17:14:06Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-26T17:14:06Z and no state change is detected: run the cheap check below, then **exit as NO-OP**.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v132 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Current state at activation 4308 (2026-12-26T13:56:56Z)
- v131 EXECUTED at activation 4303; v132 not executed. v131 cursor `discovered_id_count` 2664 / `top_rank_covered` 3300 / next batch 3301–3325 / `rank_frontier_exhausted` false.
- v131 artifact sha256 `f821f495afd6b315b619ed8db82f1e302be856d0845cf571f32840d5e6fd75c4`; script sha256 `fde0079c15705820565a6e1d179bfc52478c7f172943bc67d6a6e04012c840c3`; compact content sha256 `03526c1086241ac5216da78fa2cb38516db8d89ce9cecb5d470b2d6bd15cbac5`.
- v131 retrieved at 2026-12-26T13:44:06.075140Z; `response_sha256` `b625ef25f8ad258c9438810e9aa255eab872e374a8aca7352ca098301f5c4fb2`; `total_items_in_response` 63151; `ranked_items_in_response` 11349.
- Full gates verified at activation 4303: 324 cells / 18 passed.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v131.json   # expect f821f495afd6b315b619ed8db82f1e302be856d0845cf571f32840d5e6fd75c4
sha256sum scripts/advance_frontier_v131.py   # expect fde0079c15705820565a6e1d179bfc52478c7f172943bc67d6a6e04012c840c3
ls research_state/universe_frontier_advance_v132.json        # expect absent before execution
ls scripts/advance_frontier_v132.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v131 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v131 script is newest
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v131.json')); print(d['cursor'])"  # expect 2664 / 3300 / 3301-3325 / false
```

## Objective (activation 4309), priority order
- **(a) Frontier advance v132 — ranks 3301–3325** — ONLY if now ≥ ≈2026-12-26T17:14:06Z. Follow the v131 procedure (`scripts/advance_frontier_v131.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v131 known-id union = **2664** known ids. Window items 25 (ranks 3301–3325); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v132.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V132`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4309 if executed).
  - Create `scripts/advance_frontier_v132.py` with v132 constants: window 3301–3325, prior artifact V131, known-id reconstruction over v1–v131. Do not reuse the v131 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the exact on-disk file sha256 (payload including trailing newline) as well as compact content sha256. Record on-disk file hash externally in handoff; no self-referential hash fields.
  - Cursor → `discovered_id_count`, `top_rank_covered` 3325, next batch 3326–3350, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v131 (including v131); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified at activation 4303: 324 cells / 18 passed; re-run the full suite only when a deliverable is produced or code/test/config changes.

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
echo written