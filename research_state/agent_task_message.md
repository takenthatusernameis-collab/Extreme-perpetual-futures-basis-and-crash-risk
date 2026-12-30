# Initial task message — activation 4440 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4439** completion record (2026-12-30T06:09:50Z): NO-OP (clock gate not met); prior v146 attempt at Activation 4437 was NO-OP; v145 EXECUTED (ranks 3626–3650) at activation 4433; cursor `discovered_id_count` 2877 / `top_rank_covered` 3650 / next batch 3651–3675 / `rank_frontier_exhausted` false. v145 artifact on-disk sha256 `9c1a57dde627f183dd9329f6f835a2cf26bc35ecb70f0d2b6948ba350cc4f26b`; script sha256 `12b2b17ad21f27b699f8629ae7f6af400d99d6c29beef79f367ca94f852a55f0`. `next_hypothesis_sequence` 5.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` and `resumable-research-operations` before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v145 at 2026-12-30T05:56:41.719837Z**. Cooldown ≈3.5 h.
- **Frontier advance v146 (ranks 3651–3675) is actionable at/after ≈2026-12-30T09:26:41Z** (v145 retrieval + ≈3.5 h).
- If `date -u` is **at/after** ≈2026-12-30T09:26:41Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-30T09:26:41Z and no state change is detected: run the cheap check below, then **exit as NO-OP**.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v146 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v145.json   # expect 9c1a57dde627f183dd9329f6f835a2cf26bc35ecb70f0d2b6948ba350cc4f26b
sha256sum scripts/advance_frontier_v145.py            # expect 12b2b17ad21f27b699f8629ae7f6af400d99d6c29beef79f367ca94f852a55f0
ls research_state/universe_frontier_advance_v146.json        # expect absent before execution
ls scripts/advance_frontier_v146.py                          # expect absent before execution (create only on execution)
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v145.json')); print(d['cursor'])"  # expect 2877 / 3650 / 3651-3675 / false
python3 -c "import json; d=json.load(open('research_state/hypothesis_registry.json')); print(d['next_hypothesis_sequence'])"  # expect 5
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v145 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v145 script is newest
```

## Objective (activation 4440), priority order
- **(a) Frontier advance v146 — ranks 3651–3675** — ONLY if now ≥ ≈2026-12-30T09:26:41Z. Follow the v145 procedure (`scripts/advance_frontier_v145.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v145 known-id union = **2877** known ids. Window items 25 (ranks 3651–3675); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v146.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V146`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4440 if executed; do not copy earlier activations).
  - Create `scripts/advance_frontier_v146.py` with v146 constants: window 3651–3675, prior artifact V145, known-id reconstruction over v1–v145. Do not reuse the v145 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; no self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3675, next batch 3676–3700, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Open blockers / preconditions
- EBCR-H002/H003: need new experiment ID, independent preregistered rationale, NEW anchor/config.
- EBCR-H004: status change requires separate preregistration decision.
- Promotion of candidate→perp mapping / lifecycle status out of `discovery_only_unverified` / PIT-unverified is a separate registration decision.
- PIT historical rank remains CLOSED.
- Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; frontier discovery open-ended at rank 3650 (v145); source `ranked_items_in_response` varies between retrievals and must be recorded per retrieval; v115 file-hash discrepancy remains OPEN (on-disk v115 artifact sha256 `ce9cc3bf9da68a2d8809b8ae24cea1296be898c05cf8862dd7f804ea4f0aa43b` vs activation-4151-recorded file hash `108148ba0ef86830d136772da2a639611a4c36bd97a8fa0be9bbb42658ebae94`; v115 script sha256 `adb74cd5363eb8d0e444cc5c0a34a1bb6a972e34d87171b841c480ab1abf1604` matches; tracked, clean tree; no edit/rewrite).

## Do NOT re-run completed work
Frontier advances v1–v145 (including v140–v145); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 324 cells / 18 passed at activation 4433 (v145 delivery); re-run the full suite only when a deliverable is produced or code/test/config changes.

## Preserve invariants (must remain true and unchanged)
Exclusions n=336 (28 `basis_incomplete` + 308 `incomplete_forward_horizon`); integrated 5,010 rows / 5,346 basis observations; anchor co-primary adjusted p-values `crash_incidence_15pct` 0.24830545694889028 and `expected_shortfall_5pct_forward_mae` 0.9485; EBCR-H001 `tested_not_supported`; EBCR-H002/H003/H004 `registered_secondary_not_tested`; `next_hypothesis_sequence` 5. No frozen artifact edits, no preregistration from grid hits, no deletion or rewriting of null/contradictory/failed evidence.

## Required checks (only when a deliverable is produced)
```bash
python3 scripts/generate_grid_manifest.py --output /tmp/basis-grid-manifest.json   # expect 324 cells, config_sha256 55caedf8…
python3 -m venv .venv && .venv/bin/python -m pip install -q pytest                 # .venv is gitignored; recreate if absent
.venv/bin/python -m pytest -q tests                                                # expect 18 passed
git diff --check
```

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
