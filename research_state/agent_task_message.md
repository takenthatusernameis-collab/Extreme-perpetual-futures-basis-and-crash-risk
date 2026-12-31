# Initial task message — activation 4476 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4475** completion record (2026-12-31T08:00:06Z): **NO-OP** (gate closed for v150). v149 remains newest (retrieved 2026-12-31T07:57:54.259987Z); cursor `discovered_id_count` 2937 / `top_rank_covered` 3750 / next batch 3751–3775 / `rank_frontier_exhausted` false. v150 artifact/script absent. See this file for Activation 4474 and `research_state/agent_task_message.md` (initial task message for the next activation, 4476). v149 retrieved at 2026-12-31T07:57:54.259987Z; cursor `discovered_id_count` 2937 / `top_rank_covered` 3750 / next batch 3751–3775 / `rank_frontier_exhausted` false. v149 on-disk sha256 `c4134c215851d06d6622f7eed74466cdea82ad9cc577933fe805734fbe811c9d`; script sha256 `1c5b466cd9c2d2663e0c98fcd3bf625cfd7723b75470aaffbcb5b76caddafdb6`. v150 artifact/script absent until gate. v148 artifact on-disk sha256 `df44e33878774ae0bbf3852bae77ca7ce9dc389753f00b49f75f834baed470e7`; script sha256 `0458a2d01c80182b288d44d5b710d6e42c7666d9a39947dbae50d1936fb620c9`.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v149 at 2026-12-31T07:57:54.259987Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v150 (ranks 3751–3775) is actionable at/after ≈2026-12-31T11:27:54Z** (v149 retrieval + ≈3.5 h).
- If `date -u` is **at/after** ≈2026-12-31T11:27:54Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-31T11:27:54Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no durable_state_upkeep artifact, no manifest regeneration, no pytest rerun, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v150 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly (if v150 exists, the next window is v151, ranks 3776–3800, with gate = v150 retrieval + ≈3.5 h).

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v149.json   # expect c4134c215851d06d6622f7eed74466cdea82ad9cc577933fe805734fbe811c9d
sha256sum scripts/advance_frontier_v149.py            # expect 1c5b466cd9c2d2663e0c98fcd3bf625cfd7723b75470aaffbcb5b76caddafdb6
ls research_state/universe_frontier_advance_v150.json        # expect absent before execution
ls scripts/advance_frontier_v150.py                          # expect absent before execution (create only on execution)
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v149.json')); print(d['cursor'])"  # expect 2937 / 3750 / 3751-3775 / false
python3 -c "import json; d=json.load(open('research_state/hypothesis_registry.json')); print(d['next_hypothesis_sequence'])"  # expect 5
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v149 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v149 script is newest
```

## Objective (activation 4476 / next 4477), priority order
- **(a) Frontier advance v150 — ranks 3751–3775** — ONLY if now ≥ ≈2026-12-31T11:27:54Z. Follow the v149 procedure (`scripts/advance_frontier_v149.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v149 known-id union = **2937** known ids. Window items 25 (ranks 3751–3775); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v150.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V150`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4476 if executed; do not copy earlier activations).
  - Create `scripts/advance_frontier_v150.py` with v150 constants: window 3751–3775, prior artifact V149, known-id reconstruction over v1–v149. Do not reuse the v149 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; no self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3775, next batch 3776–3800, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above. Activation 4474 was NO-OP; Activation 4475 re-checked the v150 gate (not met); this record (4476) re-checks the v150 gate.

## Do NOT re-run completed work
Frontier advances v1–v149 (including v140–v149); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 324 cells / 18 passed at activation 4463 (v148 delivery); re-run the full suite only when a deliverable is produced or code/test/config changes.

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
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 3750 (v149, executed at 2026-12-31T07:57:54Z; next batch 3751–3775; v150 gate ≈2026-12-31T11:27:54Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,520 at v149); v115 file-hash discrepancy remains OPEN (on-disk v115 artifact sha256 `ce9cc3bf9da68a2d8809b8ae24cea1296be898c05cf8862dd7f804ea4f0aa43b` vs activation-4151-recorded file hash `108148ba0ef86830d136772da2a639611a4c36bd97a8fa0be9bbb42658ebae94`; v115 script sha256 `adb74cd5363eb8d0e444cc5c0a34a1bb6a972e34d87171b841c480ab1abf1604` matches; tracked, clean tree; no edit/rewrite); v83 file-hash discrepancy was resolved at activation 3994 (trailing-newline/serialization difference; artifact unchanged).

## Reporting
Report only verified findings. Do not commit unless explicitly asked.