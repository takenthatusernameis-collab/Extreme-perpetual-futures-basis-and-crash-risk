# Initial task message — activation 4508 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4507** completion record (2027-01-01T17:59:59Z): **NO-OP** per v1.1 addendum — v155 clock gate not met and all relevant identities unchanged; only the handoff header, this record and the next task message were updated at operator request. The last executed frontier advance remains **v154** (ranks 3851–3875, activation 4504, completed 2027-01-01T17:48:02.937319Z). Cursor `discovered_id_count` 3011 / `top_rank_covered` 3875 / next batch 3876–3900 / `rank_frontier_exhausted` false. v154 artifact on-disk sha256 `4e4eea8d876bb6cff155f986d2f7842dfc3ca1654bc8c5295e6b5327f917e02d`; v154 script sha256 `aae8be67c7fad110c537cbf82f26fe44fb858f29800cb99a610e743ab19e80c2`; v154 source response sha256 `7984c1f05fff748d4fcffc9bdf679f81053c2b200b3256154abc2bf39da49f5d`, `total_items_in_response` 63185, `ranked_items_in_response` 11759, known ids before dedup 2995, window items 25, net new candidates 16, duplicates 9, symbol collisions 0. v153 hashes unchanged (`6ef24078…` / `dd36502c…`); v152 hashes unchanged (`b8dbfa01…` / `7f1e93d8…`). v115 reconciliation recorded in `research_state/v115_hash_reconciliation_v1.json`.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v154 at 2027-01-01T17:48:02.937319Z**. Cooldown convention ≈**3.5 h**.
- Activation 4506 checked at 2027-01-01T17:55:53Z: **before** the v155 gate; classified NO-OP (operator-requested handoff/task-message update only).
- Activation 4507 checked at 2027-01-01T17:59:59Z: **before** the v155 gate; classified NO-OP (operator-requested handoff/task-message update only). ~3 h 18 m remaining.
- **Frontier advance v155 (ranks 3876–3900) is actionable at/after ≈2027-01-01T21:18:03Z** (v154 retrieval + ≈3.5 h).
- If `date -u` is **at/after** ≈2027-01-01T21:18:03Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2027-01-01T21:18:03Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no durable_state_upkeep artifact, no manifest regeneration, no pytest rerun, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v155 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly (if v155 exists, the next window is v156, ranks 3901–3925, with gate = v155 retrieval + ≈3.5 h).

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v154.json   # expect 4e4eea8d876bb6cff155f986d2f7842dfc3ca1654bc8c5295e6b5327f917e02d
sha256sum scripts/advance_frontier_v154.py                    # expect aae8be67c7fad110c537cbf82f26fe44fb858f29800cb99a610e743ab19e80c2
ls research_state/universe_frontier_advance_v155.json        # expect absent before execution
ls scripts/advance_frontier_v155.py                          # expect absent before execution (create only on execution)
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v154.json')); print(d['cursor'])"  # expect 3011 / 3875 / 3876-3900 / false
python3 -c "import json; d=json.load(open('research_state/hypothesis_registry.json')); print(d['next_hypothesis_sequence'])"  # expect 5
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v154 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v154 script is newest
```

## Objective (activation 4508 / next 4509), priority order
- **(a) Frontier advance v155 — ranks 3876–3900** — ONLY if now ≥ ≈2027-01-01T21:18:03Z. Follow the v154 procedure (`scripts/advance_frontier_v154.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v154 known-id union = **3011** known ids. Window items 25 (ranks 3876–3900); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v155.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V155`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4508 if executed; do not copy earlier activations).
  - Create `scripts/advance_frontier_v155.py` with v155 constants: window 3876–3900, prior artifact V154, known-id reconstruction over v1–v154. Do not reuse the v154 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; no self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3900, next batch 3901–3925, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above. v153 was EXECUTED at activation 4498 (2027-01-01T09:48:28.846265Z); activations 4499–4503 are NO-OP (2027-01-01T09:49:14Z–09:59:44Z); v154 was EXECUTED at activation 4504 (2027-01-01T17:48:02.937319Z); activation 4505 was NO-OP at 2027-01-01T17:51:16Z; activation 4506 was NO-OP at 2027-01-01T17:55:53Z; activation 4507 was NO-OP at 2027-01-01T17:59:59Z. Next gate: v155 at/after ≈2027-01-01T21:18:03Z.

## Do NOT re-run completed work
Frontier advances v1–v154 (including v150–v154); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 324 cells / 18 passed at activation 4488 (v151 delivery); re-run the full suite only when a deliverable is produced or code/test/config changes.

## Blocked without stated precondition
- EBCR-H002/H003: needs new experiment ID, independent preregistered rationale, NEW anchor/config.
- EBCR-H004: status change requires separate preregistration decision.
- Promotion of candidate→perp mapping / lifecycle status out of discovery_only_unverified / PIT-unverified is a separate registration decision.
- PIT historical rank remains CLOSED.

## Preserve invariants (must remain true and unchanged)
Exclusions n=336 (28 `basis_incomplete` + 308 `incomplete_forward_horizon`); integrated 5,010 rows / 5,346 basis observations; anchor co-primary adjusted p-values `crash_incidence_15pct` 0.24830545694889028 and `expected_shortfall_5pct_forward_mae` 0.9485; EBCR-H001 `tested_not_supported`; EBCR-H002/H003/H004 `registered_secondary_not_tested`; `next_hypothesis_sequence` 5. No frozen artifact edits, no preregistration from grid hits, no deletion or rewriting of null/contradictory/failed evidence. The v115, v152 and v153/v154 artifacts are frozen and unchanged; their reconciliations/hash conventions are documentation only.

## Required checks (only when a deliverable is produced)
```bash
python3 scripts/generate_grid_manifest.py --output /tmp/basis-grid-manifest.json   # expect 324 cells, config_sha256 55caedf8…
python3 -m venv .venv && .venv/bin/python -m pip install -q pytest                 # .venv is gitignored; recreate if absent
.venv/bin/python -m pytest -q tests                                                # expect 18 passed
git diff --check
```
Validate changed JSON/JSONL, YAML and schemas; inspect `git diff --check`; record exact commands and results.

## Known open blockers (current; supersedes the stale items in earlier baseline blocks)
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 3875 (v154, executed at 2027-01-01T17:48:02.937319Z; next batch 3876–3900 after v154; v155 gate ≈2027-01-01T21:18:03Z, not met at activations 4500–4503 on 2027-01-01T09:53:07Z–09:59:44Z, v154 EXECUTED at activation 4504 on 2027-01-01T17:48:02.937319Z, not met at activation 4505 on 2027-01-01T17:51:16Z, activation 4506 on 2027-01-01T17:55:53Z or activation 4507 on 2027-01-01T17:59:59Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,520 at v149, 12,765 at v150, 12,852 at v151, 12,738 at v152, 12,179 at v153, 11,759 at v154). **Resolved:** v115 file-hash discrepancy was resolved at activation 4491 (`research_state/v115_hash_reconciliation_v1.json`; on-disk `ce9cc3bf…` = indent-2 content + one trailing newline, recorded `108148ba…` = indent-2 content with no trailing newline; git blob `add0d401ec467687aa23fe23baf1cc3bd2dd6bce` matches worktree and HEAD; artifact unchanged). v83 was resolved at activation 3994 the same way. v117/v118 hash flags were documented as handoff-text outliers (on-disk and HEAD blob both `647ae10f…` for v117 and `32a77558…` for v118) without editing artifacts or the append-only log.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.