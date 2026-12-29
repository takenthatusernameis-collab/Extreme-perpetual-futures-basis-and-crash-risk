# Initial task message — activation 4424 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — latest record: Activation 4423 completion record (2026-12-29T19:23:29Z): NO-OP (clock gate not met); v143 EXECUTED (ranks 3576–3600) at activation 4413; cursor `discovered_id_count` 2844 / `top_rank_covered` 3600 / next batch 3601–3625 / `rank_frontier_exhausted` false. v143 artifact and script present.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` and `resumable-research-operations` before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v143 at 2026-12-29T18:54:58.546479Z**. Cooldown ≈3.5 h.
- **Frontier advance v144 (ranks 3601–3625) is actionable at/after ≈2026-12-29T22:24:58Z** (v143 retrieval + ≈3.5 h).
- If `date -u` is **at/after** ≈2026-12-29T22:24:58Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-29T22:24:58Z and no state change is detected: run the cheap check below, then **exit as NO-OP**.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v144 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v143.json   # expect 2d0ef3028c421bd60ccdd4558f38d7b181ba3b3bb4f67d8b8c5c6b1c6b499f9b
sha256sum scripts/advance_frontier_v143.py            # expect fda5b3d34c7c94c7aad2a8d2a4877af00a39ffa1e2401b824781b38d2b32e736
ls research_state/universe_frontier_advance_v144.json        # expect absent before execution
ls scripts/advance_frontier_v144.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v143 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v143 script is newest
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v143.json')); print(d['cursor'])"  # expect discovered_id_count 2844 / top_rank_covered 3600 / next batch 3601-3625 / rank_frontier_exhausted false
python3 -c "import json; d=json.load(open('research_state/hypothesis_registry.json')); print(d['next_hypothesis_sequence'])"  # expect 5
```

## Objective (activation 4424), priority order
- **(a) Frontier advance v144 — ranks 3601–3625** — ONLY if now ≥ ≈2026-12-29T22:24:58Z. Follow the v143 procedure (`scripts/advance_frontier_v143.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v143 known-id union = **2844** known ids. Window items 25 (ranks 3601–3625); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v144.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V144`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4424 if executed; do not copy earlier activations).
  - Create `scripts/advance_frontier_v144.py` with v144 constants: window 3601–3625, prior artifact V143, known-id reconstruction over v1–v143. Do not reuse the v143 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; no self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3625, next batch 3626–3650, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v143; candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 324 cells / 18 passed at activation 4413 (v143 delivery); re-run the full suite only when a deliverable is produced or code/test/config changes.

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
EOF
echo done
