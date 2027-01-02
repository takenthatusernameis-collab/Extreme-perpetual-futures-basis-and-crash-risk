# Initial task message — activation 4548 (EBCR-001)

Prepared 2027-01-02T17:08Z by activation 4547.

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4546** completion record (2027-01-02T17:05:09Z): **NO-OP** (clock gate not met). The last executed frontier advance remains **v158** (activation 4539, 2027-01-02T16:55:14.174517Z). Cursor `discovered_id_count` 3067 / `top_rank_covered` 3975 / next batch 3976–4000 / `rank_frontier_exhausted` false. v158 artifact on-disk sha256 `c9b6148292b540533e72ad6c395e83f3f48591d1d2b6afd0d1de4eadc4fbc51c` (compact content sha256 `f936634c9c2b67c54e376699c3d7e821f2daabcbfe381fa12f7966681227f0b7`); script `scripts/advance_frontier_v158.py` sha256 `b6cff96e1e4e10e6bc06dafca1e0d315f7b7993295942d3cae51741e339171b8`. v157 hashes unchanged (`50509f3b…` / `80c4ad70…`). v115 reconciliation recorded in `research_state/v115_hash_reconciliation_v1.json`. `next_hypothesis_sequence` 5. No `durable_state_upkeep` artifact exists after activation 2541 (`research_state/durable_state_upkeep_v981.json`, 2026-11-05T17:14:00Z); activations 2542–4546 are recorded only in the handoff.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v158 at 2027-01-02T16:55:14.174517Z** (activation 4539). Cooldown convention ≈**3.5 h**.
- **Frontier advance v159 (ranks 3976–4000) is actionable at/after ≈2027-01-03T20:25:14Z** (v158 retrieval + ≈3.5 h).
- If `date -u` is **at/after** ≈2027-01-03T20:25:14Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2027-01-03T20:25:14Z and no state change is detected: run the cheap check, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no durable_state_upkeep artifact, no manifest regeneration, no pytest rerun, no commit. (The operator may explicitly ask for a handoff/next-message update; that is the only such write permitted on a NO-OP.)
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v159 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v158.json   # expect c9b6148292b540533e72ad6c395e83f3f48591d1d2b6afd0d1de4eadc4fbc51c
sha256sum scripts/advance_frontier_v158.py                    # expect b6cff96e1e4e10e6bc06dafca1e0d315f7b7993295942d3cae51741e339171b8
ls research_state/universe_frontier_advance_v159.json        # expect absent before execution
ls scripts/advance_frontier_v159.py                          # expect absent before execution (create only on execution)
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v158.json')); print(d['cursor'])"  # expect 3067 / 3975 / 3976-4000 / false
python3 -c "import json; d=json.load(open('research_state/hypothesis_registry.json')); print(d['next_hypothesis_sequence'])"  # expect 5
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v158 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v158 script is newest
python3 - <<'PY'   # confirm newest durable_state_upkeep by activation is still v981 (activation 2541)
import json, glob
rows = [(json.load(open(p)).get('activation') or 0, p) for p in glob.glob('research_state/durable_state_upkeep_v*.json')]
print(max(rows))
PY
```

## Objective (activation 4548 / next 4548), priority order
- **(a) Frontier advance v159 — ranks 3976–4000** — ONLY if now ≥ ≈2027-01-03T20:25:14Z. Follow the v158 procedure (`scripts/advance_frontier_v158.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v158 known-id union = **3067** known ids. Window items 25 (ranks 3976–4000); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v159.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V159`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (do not copy earlier activations).
  - Create `scripts/advance_frontier_v159.py` with v159 constants: window 3976–4000, prior artifact V158, known-id reconstruction over v1–v158. Do not reuse the v158 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; no self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 4000, next batch 4001–4025, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available. Do not manufacture a test, audit or artifact while the only blocker is the clock gate.
- **(c)** NO-OP per the clock gate above. v158 was EXECUTED at activation 4539 (2027-01-02T16:55:14.174517Z); activations 4530–4538, 4540, 4541, 4542, 4543, 4544, 4545 and 4546 are NO-OP. Next gate: v160 at/after ≈T+3.5 h for ranks 4001–4025 after v159 executes at time T.

## Do NOT re-run completed work
Frontier advances v1–v158 (including v150–v158); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 324 cells / 18 passed at activation 4488 (v151 delivery) and re-verified at activation 4539 after v158 delivery (manifest regenerated to 324 cells; 18 passed). Re-run the full suite only when a deliverable is produced or code/test/config changes.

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

## Known open blockers (current)
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 3975 (v158, created 2027-01-02T16:55:14.174517Z; next batch 3976–4000 after v158; v159 gate ≈2027-01-03T20:25:14Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval. v115 file-hash discrepancy was **resolved** at activation 4491. v83 file-hash discrepancy was resolved at activation 3994. v117/v118 hash flags were documented as handoff-text outliers. No `durable_state_upkeep` artifact exists after activation 2541 (`durable_state_upkeep_v981.json`, 2026-11-05T17:14:00Z); later activations are recorded in the handoff.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.