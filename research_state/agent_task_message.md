# Initial task message — activation 4404 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — latest record: Activation 4403 completion (2026-12-29T11:16:21Z): **v142 EXECUTED** (ranks 3551–3575) at activation 4403; v141 (ranks 3526–3550) was executed at activation 4396; cursor `discovered_id_count` 2825 / `top_rank_covered` 3575 / next batch 3576–3600 / `rank_frontier_exhausted` false. v142 artifact and script present. See this file for activation 4403.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` and `resumable-research-operations` before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v142 at 2026-12-29T11:15:47.606239Z**. Cooldown ≈3.5 h.
- **Frontier advance v143 (ranks 3576–3600) is actionable at/after ≈2026-12-29T14:45:47Z** (v142 retrieval + ≈3.5 h).
- If `date -u` is **at/after** ≈2026-12-29T14:45:47Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-29T14:45:47Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no durable_state_upkeep artifact, no manifest regeneration, no pytest rerun, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v143 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v142.json   # expect 4127feaf8402d498fa78cc4d32594e35f52f6fdb0ce2d8ba21f656b61d8de2ed
sha256sum scripts/advance_frontier_v142.py            # expect 1b1d150c25db3678bd74df3f539a5605551a9f1e72b5d00b128f2d256ca80582
ls research_state/universe_frontier_advance_v143.json        # expect absent before execution
ls scripts/advance_frontier_v143.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v142 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v142 script is newest
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v142.json')); print(d['cursor'])"  # expect 2825 / 3575 / 3576-3600 / false
python3 -c "import json; d=json.load(open('research_state/hypothesis_registry.json')); print(d['next_hypothesis_sequence'])"  # expect 5
```

## Objective (activation 4404), priority order
- **(a) Frontier advance v143 — ranks 3576–3600** — ONLY if now ≥ ≈2026-12-29T14:45:47Z. Follow the v142 procedure (`scripts/advance_frontier_v142.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v142 known-id union = **2825** known ids. Window items 25 (ranks 3576–3600); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v143.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V143`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4404 if executed; do not copy earlier activations).
  - Create `scripts/advance_frontier_v143.py` with v143 constants: window 3576–3600, prior artifact V142, known-id reconstruction over v1–v142. Do not reuse the v142 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; no self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3600, next batch 3601–3625, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v142 (including v140, v141 and v142); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 324 cells / 18 passed at activation 4365; v130 delivery at 4296, v131 delivery at 4303, v136 delivery at 4348, v137 delivery at 4355, v138 delivery at 4365, v139 delivery at 4376, v140 delivery at 4386, v141 delivery at 4396 and v142 delivery at 4403 each recorded 324 cells / 18 passed; re-run the full suite only when a deliverable is produced or code/test/config changes.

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