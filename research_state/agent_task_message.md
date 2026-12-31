# Initial task message — activation 4488 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4487** completion record (2026-12-31T16:16:54Z): **NO-OP** — frontier advance v151 (ranks 3776–3800) not executed; clock gate NOT met (16:16:54Z < ≈19:30:46Z). Prior Activation 4486 record (16:14:18Z) was likewise a NO-OP. v150 remains newest. Cursor `discovered_id_count` 2949 / `top_rank_covered` 3775 / next batch 3776–3800 / `rank_frontier_exhausted` false. v150 artifact on-disk sha256 `9f9e1cea262adc08d5e8588d5826bd3640c9226b9128b9532776ff00a878e9a2`; compact content sha256 `d79ba790feff005f50415ceb038d3d1e6b4bb8ad15cdfc36504f444b41392abb`; v150 script sha256 `37a04a2b114a8fe47908375f39a43fca96df3cda222ba377f99f5cff5870c230`. v149 on-disk sha256 `c4134c215851d06d6622f7eed74466cdea82ad9cc577933fe805734fbe811c9d`; script sha256 `1c5b466cd9c2d2663e0c98fcd3bf625cfd7723b75470aaffbcb5b76caddafdb6`. v148 artifact on-disk sha256 `df44e33878774ae0bbf3852bae77ca7ce9dc389753f00b49f75f834baed470e7`; script sha256 `0458a2d01c80182b288d44d5b710d6e42c7666d9a39947dbae50d1936fb620c9`.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v150 at 2026-12-31T16:00:46.333258Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v151 (ranks 3776–3800) is actionable at/after ≈2026-12-31T19:30:46Z** (v150 retrieval + ≈3.5 h).
- If `date -u` is **at/after** ≈2026-12-31T19:30:46Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-31T19:30:46Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no durable_state_upkeep artifact, no manifest regeneration, no pytest rerun, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v151 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly (if v151 exists, the next window is v152, ranks 3801–3825, with gate = v151 retrieval + ≈3.5 h).

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v150.json   # expect 9f9e1cea262adc08d5e8588d5826bd3640c9226b9128b9532776ff00a878e9a2
sha256sum scripts/advance_frontier_v150.py            # expect 37a04a2b114a8fe47908375f39a43fca96df3cda222ba377f99f5cff5870c230
ls research_state/universe_frontier_advance_v151.json        # expect absent before execution
ls scripts/advance_frontier_v151.py                          # expect absent before execution (create only on execution)
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v150.json')); c=d['cursor']; print(c['discovered_id_count'], c['top_rank_covered'], c['next_batch_start_rank'], c['next_batch_end_rank'], c['rank_frontier_exhausted'])"  # expect 2949 / 3775 / 3776 / 3800 / false
python3 -c "import json; d=json.load(open('research_state/hypothesis_registry.json')); print(d['next_hypothesis_sequence'])"  # expect 5
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v150 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v150 script is newest
```

## Objective (activation 4488 / next 4488), priority order
- **(a) Frontier advance v151 — ranks 3776–3800** — ONLY if now ≥ ≈2026-12-31T19:30:46Z. Follow the v150 procedure (`scripts/advance_frontier_v150.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v150 known-id union = **2949** known ids. Window items 25 (ranks 3776–3800); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v151.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V151`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4488 if executed; do not copy earlier activations).
  - Create `scripts/advance_frontier_v151.py` with v151 constants: window 3776–3800, prior artifact V150, known-id reconstruction over v1–v150. Do not reuse the v150 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; no self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3800, next batch 3801–3825, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above. v150 was EXECUTED at activation 4480 (2026-12-31T16:00:46.333258Z); Activation 4486 (2026-12-31T16:14:18Z) and Activation 4487 (2026-12-31T16:16:54Z) re-checked the v151 gate and classified NO-OP. This message (4488) re-checks the same gate.

## Do NOT re-run completed work
Frontier advances v1–v150 (including v149–v150); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 324 cells / 18 passed at activation 4463 (v148 delivery); re-run the full suite only when a deliverable is produced or code/test/config changes.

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
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 3775 (v150, executed at 2026-12-31T16:00:46.333258Z; next batch 3776–3800; v151 gate ≈2026-12-31T19:30:46Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,520 at v149, 12,765 at v150); v115 file-hash discrepancy remains OPEN (on-disk v115 artifact sha256 `ce9cc3bf9da68a2d8809b8ae24cea1296be898c05cf8862dd7f804ea4f0aa43b` vs activation-4151-recorded file hash `108148ba0ef86830d136772da2a639611a4c36bd97a8fa0be9bbb42658ebae94`; v115 script sha256 `adb74cd5363eb8d0e444cc5c0a34a1bb6a972e34d87171b841c480ab1abf1604` matches; tracked, clean tree; no edit/rewrite); v83 file-hash discrepancy was resolved at activation 3994 (trailing-newline/serialization difference; artifact unchanged).

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
