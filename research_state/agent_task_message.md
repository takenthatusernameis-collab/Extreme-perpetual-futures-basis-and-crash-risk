# Initial task message — activation 4452 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4451** completion record (2026-12-30T13:59:31Z): **NO-OP** (clock gate not met). Note: two duplicate **Activation 4448** records exist (both 2026-12-30T13:53:39Z); they are substantively identical and were not edited. v146 EXECUTED (ranks 3651–3675) at Activation 4443 (2026-12-30T13:38:00Z); cursor `discovered_id_count` 2889 / `top_rank_covered` 3675 / next batch 3676–3700 / `rank_frontier_exhausted` false. v146 artifact on-disk sha256 `d292537b9435417942c7c1c43385f358dab5d71160aa6bf1bd12845421302a95`; script sha256 `88208cf25cd29ff8996be05b826b37029451c4b2db5292d25f899b097681417d`. v147 artifact/script absent. See the Activation 4450 and 4451 records in the handoff; this file is the initial task message for Activation 4452.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v146 at 2026-12-30T13:38:00.302418Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v147 (ranks 3676–3700) is actionable at/after ≈2026-12-30T17:08:00Z** (v146 retrieval + ≈3.5 h).
- If `date -u` is **at/after** ≈2026-12-30T17:08:00Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-30T17:08:00Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no durable_state_upkeep artifact, no manifest regeneration, no pytest rerun, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v147 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v146.json   # expect d292537b9435417942c7c1c43385f358dab5d71160aa6bf1bd12845421302a95
sha256sum scripts/advance_frontier_v146.py            # expect 88208cf25cd29ff8996be05b826b37029451c4b2db5292d25f899b097681417d
ls research_state/universe_frontier_advance_v147.json        # expect absent before execution
ls scripts/advance_frontier_v147.py                          # expect absent before execution (create only on execution)
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v146.json')); print(d['cursor'])"  # expect 2889 / 3675 / 3676-3700 / false
python3 -c "import json; d=json.load(open('research_state/hypothesis_registry.json')); print(d['next_hypothesis_sequence'])"  # expect 5
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v146 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v146 script is newest
```

## Objective (activation 4452), priority order
- **(a) Frontier advance v147 — ranks 3676–3700** — ONLY if now ≥ ≈2026-12-30T17:08:00Z. Follow the v146 procedure (`scripts/advance_frontier_v146.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v146 known-id union = **2889** known ids. Window items 25 (ranks 3676–3700); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v147.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V147`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4452 if executed; do not copy earlier activations).
  - Create `scripts/advance_frontier_v147.py` with v147 constants: window 3676–3700, prior artifact V146, known-id reconstruction over v1–v146. Do not reuse the v146 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; no self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3700, next batch 3701–3725, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above. Activation 4443's gate was met (v146 executed); Activations 4444, 4445, 4446, 4447, 4448, 4449, 4450 and 4451 re-checks were NOT met; Activation 4452 re-checks the v147 gate.

## Open blockers / preconditions
- EBCR-H002/H003: need new experiment ID, independent preregistered rationale, NEW anchor/config.
- EBCR-H004: status change requires separate preregistration decision.
- Promotion of candidate→perp mapping / lifecycle status out of `discovery_only_unverified` / PIT-unverified is a separate registration decision.
- PIT historical rank remains CLOSED.
- Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; frontier discovery open-ended at rank 3675 (v146); source `ranked_items_in_response` varies between retrievals and must be recorded per retrieval; v115 file-hash discrepancy remains OPEN.
- Two duplicate Activation 4448 records exist in the handoff (same timestamp, substantively identical); this is an audit note, not a state change.

## Do NOT re-run completed work
Frontier advances v1–v146 (including v140–v146); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 324 cells / 18 passed at activation 4443 (v146 delivery); re-run the full suite only when a deliverable is produced or code/test/config changes.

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
