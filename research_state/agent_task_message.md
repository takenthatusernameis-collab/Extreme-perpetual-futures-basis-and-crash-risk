# Initial task message — activation 4468 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4467** completion record (2026-12-31T01:17:24Z): **NO-OP** (clock gate not met). v148 EXECUTED (ranks 3701–3725) at activation 4463 (2026-12-31T01:12:26.358288Z); cursor `discovered_id_count` 2917 / `top_rank_covered` 3725 / next batch 3726–3750 / `rank_frontier_exhausted` false. v148 artifact on-disk sha256 `df44e33878774ae0bbf3852bae77ca7ce9dc389753f00b49f75f834baed470e7`; script sha256 `0458a2d01c80182b288d44d5b710d6e42c7666d9a39947dbae50d1936fb620c9`. v149 artifact/script absent. See this file for Activation 4467 and `research_state/agent_task_message.md` (initial task message for the next activation, 4468).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v148 at 2026-12-31T01:12:26.358288Z**. Cooldown convention ≈**3.5 h**.
- If **v149 is absent** at activation start: frontier advance **v149 (ranks 3726–3750)** is actionable at/after ≈**2026-12-31T04:42:26Z** (v148 retrieval + ≈3.5 h).
- If **v149 exists** and is newest: its `created_at_utc` / `source.retrieved_at_utc` defines the next gate. Re-read it, then advance to **v150 (ranks 3751–3775)** at/after v149 retrieval + ≈3.5 h. Do not duplicate v149; if v149 is not newest, advance from the newest artifact and update the next batch accordingly.
- If `date -u` is before the applicable gate and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no durable_state_upkeep artifact, no manifest regeneration, no pytest rerun, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v148.json   # expect df44e33878774ae0bbf3852bae77ca7ce9dc389753f00b49f75f834baed470e7
sha256sum scripts/advance_frontier_v148.py            # expect 0458a2d01c80182b288d44d5b710d6e42c7666d9a39947dbae50d1936fb620c9
ls research_state/universe_frontier_advance_v149.json        # expect absent if v149 not yet executed
ls scripts/advance_frontier_v149.py                          # expect absent if v149 not yet executed
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v148.json')); print(d['cursor'])"  # expect 2917 / 3725 / 3726-3750 / false
python3 -c "import json; d=json.load(open('research_state/hypothesis_registry.json')); print(d['next_hypothesis_sequence'])"  # expect 5
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm newest frontier artifact
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm newest script
```

## Objective (activation 4468), priority order
- **(a) Frontier advance for the next batch** — execute only if the applicable gate is met and no newer artifact exists. If v149 is absent and ≥ ≈2026-12-31T04:42:26Z, execute **v149 (ranks 3726–3750)**. If v149 exists and its retrieval + ≈3.5 h has elapsed, execute **v150 (ranks 3751–3775)**. Follow the v148 procedure (`scripts/advance_frontier_v148.py`) with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–(N−1) known-id union. v148 recorded `known_ids_before_dedup` 2907 and 10 net new (cursor 2917); re-read v148 and use its actual values for v150. Window items 25; record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v149.json` (or `..._v150.json`), artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V149`/`-V150`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4468 if executed; do not copy earlier activations).
  - Create `scripts/advance_frontier_v149.py` (or `..._v150.py`) with that version's constants: window, prior artifact, known-id reconstruction over v1–(N−1). Do not reuse a prior script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; no self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` = window end, next batch = window end + 1 to +25, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Open blockers / preconditions
- EBCR-H002/H003: need new experiment ID, independent preregistered rationale, NEW anchor/config.
- EBCR-H004: status change requires separate preregistration decision.
- Promotion of candidate→perp mapping / lifecycle status out of `discovery_only_unverified` / PIT-unverified is a separate registration decision.
- PIT historical rank remains CLOSED.
- Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; frontier discovery open-ended at rank 3725 (v148); source `ranked_items_in_response` varies between retrievals and must be recorded per retrieval (12,245 at v148); v115 file-hash discrepancy remains OPEN.
- v83 file-hash discrepancy was resolved at activation 3994 (trailing-newline/serialization difference; artifact unchanged).

## Do NOT re-run completed work
Frontier advances v1–v148 (including v140–v148); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 324 cells / 18 passed at activation 4463 (v148 delivery); re-run the full suite only when a deliverable is produced or code/test/config changes.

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