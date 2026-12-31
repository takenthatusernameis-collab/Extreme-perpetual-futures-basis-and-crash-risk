# Initial task message — activation 4492 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4491** completion record (2026-12-31T21:55Z): **NO-OP** for the frontier objective — clock gate not met for frontier advance v152 (ranks 3801–3825) — plus one non-contaminating integrity audit that resolved the open v115 file-hash discrepancy (same indent-2/no-trailing-newline serialization convention as v83); frozen v115 artifact byte-identical, unchanged; no commit. Prior Activation 4490 record (21:52:06Z) was NO-OP. v151 is newest and was EXECUTED at activation 4488 (2026-12-31T21:47:11Z): ranks 3776–3800, 16 new candidates, 9 duplicates, 0 collisions. Cursor `discovered_id_count` 2965 / `top_rank_covered` 3800 / next batch 3801–3825 / `rank_frontier_exhausted` false. v151 artifact on-disk sha256 `1683bb37dff359ac7e542cf52c2e80fea35c193eaed29fb80c31de79da1fc5be`; v151 script sha256 `e85f1ef6014ddfada1f18e552c44897413d9cd29adc209115f27bada24f44966`. v150 hashes unchanged (`9f9e1cea262adc08d5e8588d5826bd3640c9226b9128b9532776ff00a878e9a2` / `37a04a2b114a8fe47908375f39a43fca96df3cda222ba377f99f5cff5870c230`); v149 artifact sha256 `c4134c215851d06d6622f7eed74466cdea82ad9cc577933fe805734fbe811c9d` / script sha256 `1c5b466cd9c2d2663e0c98fcd3bf625cfd7723b75470aaffbcb5b76caddafdb6`. The v115 discrepancy is now RESOLVED and recorded in `research_state/v115_hash_reconciliation_v1.json`; do not treat it as open.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v151 at 2026-12-31T21:47:11.061909Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v152 (ranks 3801–3825) is actionable at/after ≈2027-01-01T01:17:11Z** (v151 retrieval + ≈3.5 h).
- If `date -u` is **at/after** ≈2027-01-01T01:17:11Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2027-01-01T01:17:11Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no durable_state_upkeep artifact, no manifest regeneration, no pytest rerun, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v152 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly (if v152 exists, the next window is v153, ranks 3826–3850, with gate = v152 retrieval + ≈3.5 h).

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v151.json   # expect 1683bb37dff359ac7e542cf52c2e80fea35c193eaed29fb80c31de79da1fc5be
sha256sum scripts/advance_frontier_v151.py              # expect e85f1ef6014ddfada1f18e552c44897413d9cd29adc209115f27bada24f44966
ls research_state/universe_frontier_advance_v152.json        # expect absent before execution
ls scripts/advance_frontier_v152.py                          # expect absent before execution (create only on execution)
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v151.json')); print(d['cursor'])"  # expect 2965 / 3800 / 3801-3825 / false
python3 -c "import json; d=json.load(open('research_state/hypothesis_registry.json')); print(d['next_hypothesis_sequence'])"  # expect 5
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v151 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v151 script is newest
```

## Objective (activation 4492 / next 4493), priority order
- **(a) Frontier advance v152 — ranks 3801–3825** — ONLY if now ≥ ≈2027-01-01T01:17:11Z. Follow the v151 procedure (`scripts/advance_frontier_v151.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v151 known-id union = **2965** known ids. Window items 25 (ranks 3801–3825); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v152.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V152`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4492 if executed; do not copy earlier activations).
  - Create `scripts/advance_frontier_v152.py` with v152 constants: window 3801–3825, prior artifact V151, known-id reconstruction over v1–v151. Do not reuse the v151 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; no self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3825, next batch 3826–3850, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available. (The v115 blocker is already resolved at 4491 — do not re-open it.)
- **(c)** NO-OP per the clock gate above. v151 was EXECUTED at activation 4488 (2026-12-31T21:47:11.061909Z); activations 4489, 4490 and 4491 were NO-OP (4491 additionally resolved the v115 hash reconciliation). Next gate: v152 at/after ≈2027-01-01T01:17:11Z.

## Do NOT re-run completed work
Frontier advances v1–v151 (including v150–v151); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 324 cells / 18 passed at activation 4488 (v151 delivery); re-run the full suite only when a deliverable is produced or code/test/config changes.

## Blocked without stated precondition
- EBCR-H002/H003: needs new experiment ID, independent preregistered rationale, NEW anchor/config.
- EBCR-H004: status change requires separate preregistration decision.
- Promotion of candidate→perp mapping / lifecycle status out of discovery_only_unverified / PIT-unverified is a separate registration decision.
- PIT historical rank remains CLOSED.

## Preserve invariants (must remain true and unchanged)
Exclusions n=336 (28 `basis_incomplete` + 308 `incomplete_forward_horizon`); integrated 5,010 rows / 5,346 basis observations; anchor co-primary adjusted p-values `crash_incidence_15pct` 0.24830545694889028 and `expected_shortfall_5pct_forward_mae` 0.9485; EBCR-H001 `tested_not_supported`; EBCR-H002/H003/H004 `registered_secondary_not_tested`; `next_hypothesis_sequence` 5. No frozen artifact edits, no preregistration from grid hits, no deletion or rewriting of null/contradictory/failed evidence. The v115 artifact is frozen and unchanged; its reconciliation is documentation only.

## Required checks (only when a deliverable is produced)
```bash
python3 scripts/generate_grid_manifest.py --output /tmp/basis-grid-manifest.json   # expect 324 cells, config_sha256 55caedf8…
python3 -m venv .venv && .venv/bin/python -m pip install -q pytest                 # .venv is gitignored; recreate if absent
.venv/bin/python -m pytest -q tests                                                # expect 18 passed
git diff --check
```
Validate changed JSON/JSONL, YAML and schemas; inspect `git diff --check`; record exact commands and results.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 3800 (v151, executed at 2026-12-31T21:47:11.061909Z; next batch 3801–3825 after v151; v152 gate ≈2027-01-01T01:17:11Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,520 at v149, 12,765 at v150, 12,852 at v151). **Resolved:** v115 file-hash discrepancy was resolved at activation 4491 (`research_state/v115_hash_reconciliation_v1.json`; on-disk `ce9cc3bf…` = indent-2 content + one trailing newline, recorded `108148ba…` = indent-2 content with no trailing newline; git blob `add0d401ec467687aa23fe23baf1cc3bd2dd6bce` matches worktree and HEAD; artifact unchanged). v83 was resolved at activation 3994 the same way.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.