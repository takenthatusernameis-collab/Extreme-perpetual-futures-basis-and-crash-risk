# Agent task message (EBCR-001) — activation 4215

## Read first (required)
- `research_state/agent_handoff.md` — activation 4214 completion record appended (2026-12-24T02:30:25Z; v121 EXECUTED). See also the prior task record in the handoff (activation 4214).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v121 at 2026-12-24T02:28:42.587599Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v122 (ranks 3051–3075) is actionable at/after ≈2026-12-24T05:58:42Z.**
- If `date -u` is **at/after** ≈2026-12-24T05:58:42Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-24T05:58:42Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit. Record activation 4216 pending.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v122 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v121.json  # expect 927ca9365a48a6e3a8a2d6b3433ab4437f38a9ff30273f6dbb0afc5385d8d358
sha256sum scripts/advance_frontier_v121.py  # expect 3c0865f3b8feb265abc724c32c9694b18f2e076ac54736b3ead0bfc9f42a2068
ls research_state/universe_frontier_advance_v122.json        # expect absent before execution
ls scripts/advance_frontier_v122.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v121 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                     # confirm v121 script is newest
```

## Objective (activation 4215), priority order
- **(a) Frontier advance v122 — ranks 3051–3075** — ONLY if now ≥ ≈2026-12-24T05:58:42Z. Follow the v121 procedure (`scripts/advance_frontier_v121.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v121 observed-id union = 2490 known ids), write `research_state/universe_frontier_advance_v122.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V122`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (not hard-coded to 4215 if a later activation executes). Cursor → `discovered_id_count`, `top_rank_covered` 3075, next batch 3076–3100. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (11925 at v121; counts vary per retrieval).
- Create `scripts/advance_frontier_v122.py` (new script with v122 constants: window 3051–3075, prior artifact V121, known-id reconstruction over v1–v121). Do not reuse the v121 script's hardcoded v121 output path or activation number.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v121 (including v121); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 4214; re-run the full suite only when a deliverable is produced or code/test/config changes.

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
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 3050 (v122 gate ≈2026-12-24T05:58:42Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12279 at v120, 11925 at v121); v115 hash-discrepancy flag remains OPEN (on-disk `ce9cc3bf9da68a2d8809b8ae24cea1296be898c05cf8862dd7f804ea4f0aa43b` vs activation-4151-recorded `108148ba0ef86830d136772da2a639611a4c36bd97a8fa0be9bbb42658ebae94`; v115 script matches; no frozen edit).

## Next activation
Activation 4216 pending: same clock gate; re-check at/after ≈2026-12-24T05:58:42Z for frontier advance v122 (ranks 3051–3075), next batch 3076–3100 after v122. Before executing, re-read the latest frontier artifact; if v122 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
