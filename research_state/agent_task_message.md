# Initial task message — activation 4294 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4293** completion record (2026-12-26T00:52:04Z), classified NO-OP (clock gate not met).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` and `resumable-research-operations` before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v129 at 2026-12-26T00:41:27.184160Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v130 (ranks 3251–3275) is actionable at/after ≈2026-12-26T04:11:27Z.**
- If `date -u` is **at/after** ≈2026-12-26T04:11:27Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-26T04:11:27Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no durable_state_upkeep artifact, no manifest regeneration, no pytest rerun, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit. Record activation 4294 pending.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v130 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Current state at activation 4293 (2026-12-26T00:52:04Z)
- v129 EXECUTED at activation 4287; v130 not executed. v129 cursor `discovered_id_count` 2632 / `top_rank_covered` 3250 / next batch 3251–3275 / `rank_frontier_exhausted` false (re-read from the artifact).
- v129 artifact sha256 `8b86a710a19da26680e9ca799c5ce73fbda6ca7c5ab0d4d9f134d3fc8158b52c`; script sha256 `15388a3d243d944dc9679e8d2ed5ead10dc1f4a8bd0a8e060caca5080105003d`; compact content sha256 `8359ba7029e86c1803272ead4cbee49347f8f8b64110d7f74dfc3ef5c517cc5d`.
- v129 retrieved at 2026-12-26T00:41:27.184160Z; `response_sha256` `0ccb024478f2b574392f1ae3e8c76ab945617216c82d1c1362df5ab4d00b7c7f`; `total_items_in_response` 63151; `ranked_items_in_response` 11861.
- Latest completed workflow run in `research_state/workflow_run_diagnostics.jsonl`: run 51845859579 at 2026-12-25T20:47:48Z (head_sha 87b6f333), before the v129 retrieval; no new source event after v129.
- Full gates verified at activation 4287: 324 cells / 18 passed (manifest config_sha256 `55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`).

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v129.json  # expect 8b86a710a19da26680e9ca799c5ce73fbda6ca7c5ab0d4d9f134d3fc8158b52c
sha256sum scripts/advance_frontier_v129.py  # expect 15388a3d243d944dc9679e8d2ed5ead10dc1f4a8bd0a8e060caca5080105003d
ls research_state/universe_frontier_advance_v130.json        # expect absent before execution
ls scripts/advance_frontier_v130.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v129 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v129 script is newest
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v129.json')); print(d['cursor'])"  # expect 2632 / 3250 / 3251-3275 / false
```

## Objective (activation 4294), priority order
- **(a) Frontier advance v130 — ranks 3251–3275** — ONLY if now ≥ ≈2026-12-26T04:11:27Z. Follow the v129 procedure (`scripts/advance_frontier_v129.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response` (11861 at v129; counts vary per retrieval).
  - Dedup against the reconstructed v1–v129 known-id union = **2632** known ids. Window items 25 (ranks 3251–3275); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v130.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V130`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4294 if executed; do not copy 4287).
  - Create `scripts/advance_frontier_v130.py` with v130 constants: window 3251–3275, prior artifact V129, known-id reconstruction over v1–v129. Do not reuse the v129 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; do not store self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count`, `top_rank_covered` 3275, next batch 3276–3300, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v129 (including v129); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified at activation 4287: 324 cells / 18 passed; re-run the full suite only when a deliverable is produced or code/test/config changes.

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

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
