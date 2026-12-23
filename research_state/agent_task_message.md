# Agent task message (EBCR-001) — activation 4182

## Read first (required)
- `research_state/agent_handoff.md` — activation 4181 completion record appended (2026-12-23T10:31:05Z; v119 NOT executed, gate not met). See also `research_state/agent_task_message.md` (activation 4181, prior task).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v118 at 2026-12-23T10:27:43.043958Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v119 (ranks 2976–3000) is actionable at/after ≈2026-12-23T13:57:43Z.**
- If `date -u` is **at/after** ≈2026-12-23T13:57:43Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-23T13:57:43Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v119 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v118.json  # expect 32a7755810a702a7ff984ff6c52adcffac18f1451aee5719a30feaf38574d03e (on-disk; handoff-recorded fb13be91... is an open discrepancy)
sha256sum scripts/advance_frontier_v118.py   # expect 9fc481998f7904d239e156483aa14d53439727cb64e3b707ce6512951c438352
ls research_state/universe_frontier_advance_v119.json        # expect absent before execution
ls scripts/advance_frontier_v119.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v118 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                     # confirm v118 script is newest
```

## Objective (activation 4182), priority order
- **(a) Frontier advance v119 — ranks 2976–3000** — ONLY if now ≥ ≈2026-12-23T13:57:43Z. Follow the v118 procedure (`scripts/advance_frontier_v118.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v118 observed-id union = 2443 known ids), write `research_state/universe_frontier_advance_v119.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V119`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (not hard-coded to 4182 if a later activation executes). Cursor → `discovered_id_count`, `top_rank_covered` 3000, next batch 3001–3025. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (12,341 at v118; counts vary per retrieval).
- Create `scripts/advance_frontier_v119.py` (new script with v119 constants: window 2976–3000, prior artifact V118, known-id reconstruction over v1–v118). Do not reuse the v118 script's hardcoded v118 output path or activation number.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v118 (including v118); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 4179; re-run the full suite only when a deliverable is produced or code/test/config changes.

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

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 2975 (v119 gate ≈2026-12-23T13:57:43Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,341 at v118); v83 file-hash discrepancy RESOLVED at activation 3994; v115 artifact hash discrepancy OPEN; v117 on-disk/committed sha256 `647ae10f...` vs handoff-recorded `877398a4...` OPEN — committed blob in `333d345e` matches on-disk, so the artifact content is stable and the handoff text is the outlier; v118 on-disk sha256 `32a77558...` vs handoff-recorded `fb13be91...` OPEN (same pattern). Reconciliation without editing the artifact remains outstanding.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
EOF
