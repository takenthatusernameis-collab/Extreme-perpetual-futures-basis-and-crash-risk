# Initial task message — activation 4498 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4497** completion record (2027-01-01T02:16:50Z): **NO-OP** — v153 clock gate not met; no frontier artifact, no CoinPaprika probe, no manifest regeneration, no pytest rerun, no commit. v152 remains newest and was EXECUTED at activation 4496 (2027-01-01T02:13:38Z). Cursor `discovered_id_count` 2981 / `top_rank_covered` 3825 / next batch 3826–3850 / `rank_frontier_exhausted` false. v152 artifact on-disk sha256 `b8dbfa01322670339cc862784ec51972e8374b2af2f7823f07feccd2be6cb348`; script sha256 `7f1e93d81ddaab762cdde89bfbe806dc661a7de56631f7648f9b136280998c57`. v151 hashes unchanged. v115 reconciliation recorded in `research_state/v115_hash_reconciliation_v1.json`; v152 compact hash convention is `json.dumps(obj, sort_keys=True, separators=(",",":"))` = `4aa551f58f10d3ac0c273e4eb945a2b41c2a91e907e4107be11e5fdbb115dd68` (on-disk hash includes the trailing newline).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v152 at 2027-01-01T02:13:38.527144Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v153 (ranks 3826–3850) is actionable at/after ≈2027-01-01T05:43:38Z** (v152 retrieval + ≈3.5 h).
- If `date -u` is **at/after** ≈2027-01-01T05:43:38Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2027-01-01T05:43:38Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no durable_state_upkeep artifact, no manifest regeneration, no pytest rerun, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v153 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly (if v153 exists, the next window is v154, ranks 3851–3875, with gate = v153 retrieval + ≈3.5 h).

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v152.json   # expect b8dbfa01322670339cc862784ec51972e8374b2af2f7823f07feccd2be6cb348
sha256sum scripts/advance_frontier_v152.py              # expect 7f1e93d81ddaab762cdde89bfbe806dc661a7de56631f7648f9b136280998c57
ls research_state/universe_frontier_advance_v153.json        # expect absent before execution
ls scripts/advance_frontier_v153.py                          # expect absent before execution (create only on execution)
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v152.json')); print(d['cursor'])"  # expect 2981 / 3825 / 3826-3850 / false
python3 -c "import json; d=json.load(open('research_state/hypothesis_registry.json')); print(d['next_hypothesis_sequence'])"  # expect 5
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v152 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v152 script is newest
```

## Objective (activation 4498 / next 4499), priority order
- **(a) Frontier advance v153 — ranks 3826–3850** — ONLY if now ≥ ≈2027-01-01T05:43:38Z. Follow the v152 procedure (`scripts/advance_frontier_v152.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v152 known-id union = **2981** known ids. Window items 25 (ranks 3826–3850); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v153.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V153`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4498 if executed; do not copy earlier activations).
  - Create `scripts/advance_frontier_v153.py` with v153 constants: window 3826–3850, prior artifact V152, known-id reconstruction over v1–v152. Do not reuse the v152 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; no self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3850, next batch 3851–3875, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above. v152 was EXECUTED at activation 4496 (2027-01-01T02:13:38.527144Z); activation 4497 was NO-OP. Next gate: v153 at/after ≈2027-01-01T05:43:38Z.

## Do NOT re-run completed work
Frontier advances v1–v152 (including v150–v152); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 324 cells / 18 passed at activation 4488 (v151 delivery); re-run the full suite only when a deliverable is produced or code/test/config changes.

## Blocked without stated precondition
- EBCR-H002/H003: needs new experiment ID, independent preregistered rationale, NEW anchor/config.
- EBCR-H004: status change requires separate preregistration decision.
- Promotion of candidate→perp mapping / lifecycle status out of discovery_only_unverified / PIT-unverified is a separate registration decision.
- PIT historical rank remains CLOSED.

## Preserve invariants (must remain true and unchanged)
Exclusions n=336 (28 `basis_incomplete` + 308 `incomplete_forward_horizon`); integrated 5,010 rows / 5,346 basis observations; anchor co-primary adjusted p-values `crash_incidence_15pct` 0.24830545694889028 and `expected_shortfall_5pct_forward_mae` 0.9485; EBCR-H001 `tested_not_supported`; EBCR-H002/H003/H004 `registered_secondary_not_tested`; `next_hypothesis_sequence` 5. No frozen artifact edits, no preregistration from grid hits, no deletion or rewriting of null/contradictory/failed evidence. The v115 and v152 artifacts are frozen and unchanged; their reconciliations/hash conventions are documentation only.

## Required checks (only when a deliverable is produced)
```bash
python3 scripts/generate_grid_manifest.py --output /tmp/basis-grid-manifest.json   # expect 324 cells, config_sha256 55caedf8…
python3 -m venv .venv && .venv/bin/python -m pip install -q pytest                 # .venv is gitignored; recreate if absent
.venv/bin/python -m pytest -q tests                                                # expect 18 passed
git diff --check
```
Validate changed JSON/JSONL, YAML and schemas; inspect `git diff --check`; record exact commands and results.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 3825 (v152, executed at 2027-01-01T02:13:38.527144Z; next batch 3826–3850 after v152; v153 gate ≈2027-01-01T05:43:38Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,520 at v149, 12,765 at v150, 12,852 at v151, 12,738 at v152). **Resolved:** v115 file-hash discrepancy was resolved at activation 4491 (`research_state/v115_hash_reconciliation_v1.json`; on-disk `ce9cc3bf…` = indent-2 content + one trailing newline, recorded `108148ba…` = indent-2 content with no trailing newline; git blob `add0d401ec467687aa23fe23baf1cc3bd2dd6bce` matches worktree and HEAD; artifact unchanged). v83 was resolved at activation 3994 the same way.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
EOF