# Initial task message — activation 4539 (EBCR-001)

Prepared 2027-01-02T10:23:55Z by activation 4538.

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4538** completion record (2027-01-02T10:23:55Z): **NO-OP** per v1.1 addendum — v158 clock gate not met (≈3 h 16 m remaining) and all relevant identities unchanged; handoff header, this record, and the next task message were updated at operator request. The prior record is **Activation 4537** (2027-01-02T10:22:26Z), also NO-OP; before it **Activation 4536** (2027-01-02T10:19:54Z), also NO-OP; before it **Activation 4535** (2027-01-02T10:17:47Z), also NO-OP; before it **Activation 4534** (2027-01-02T10:15:53Z), also NO-OP; before it **Activation 4533** (2027-01-02T10:14:49Z), also NO-OP; before it **Activation 4532** (2027-01-02T10:12:39Z), also NO-OP; before it **Activation 4531** (2027-01-02T10:11:28Z), also NO-OP; and before it **Activation 4530** (2027-01-02T10:11:01Z), also NO-OP; and before it **Activation 4529** (2027-01-02T10:10:22Z): **EXECUTED** frontier advance **v157 (ranks 3926–3950)**. The last executed frontier advance remains **v157**. Cursor discovered_id_count 3050 / top_rank_covered 3950 / next batch 3951–3975 / rank_frontier_exhausted false. v157 artifact on-disk sha256 `50509f3b954227e62f7fc8abee7bb2248851c8671484bf6e70784b3280242d35` (compact content sha256 `101c9ce0bb4319f8969a0bfa051f27a6d5f1d0acc02265b1b48c922447678049`); script `scripts/advance_frontier_v157.py` sha256 `80c4ad70aa3843e092a82bbdafe6d0a24045bb54e75d07ad6e4eecbf4dcda9e1`. v157 source response sha256 `8ab5e061173858c2da732d6eb84667a07ba1bb0866f096afe39b81010388ad30`, `total_items_in_response` 63185, `ranked_items_in_response` 11681, known ids before dedup 3040, window items 25, net new candidates 10, duplicates 15, symbol collisions 0. v156 hashes unchanged (`d060dad3…` / `78b7f22e…`). next_hypothesis_sequence 5.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v157 at 2027-01-02T10:10:22.736183Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v158 (ranks 3951–3975) is actionable at/after ≈2027-01-02T13:40:22Z** (v157 retrieval + ≈3.5 h).
- Activations 4530–4538 checked between 2027-01-02T10:11:01Z and 2027-01-02T10:23:55Z, all **before** the v158 gate; each classified NO-OP.
- If `date -u` is **at/after** ≈2027-01-02T13:40:22Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2027-01-02T13:40:22Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no durable_state_upkeep artifact, no manifest regeneration, no pytest rerun, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v158 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v157.json   # expect 50509f3b954227e62f7fc8abee7bb2248851c8671484bf6e70784b3280242d35
sha256sum scripts/advance_frontier_v157.py                    # expect 80c4ad70aa3843e092a82bbdafe6d0a24045bb54e75d07ad6e4eecbf4dcda9e1
sha256sum research_state/hypothesis_registry.json             # expect d5b299bf092b4ed60d0e67b7e55c856b5b4ba0b1569515dbec685a7c86adc154
ls research_state/universe_frontier_advance_v158.json        # expect absent before execution
ls scripts/advance_frontier_v158.py                          # expect absent before execution (create only on execution)
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v157.json')); print(d['cursor'])"  # expect 3050 / 3950 / 3951-3975 / false
python3 -c "import json; d=json.load(open('research_state/hypothesis_registry.json')); print(d['next_hypothesis_sequence'])"  # expect 5
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v157 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v157 script is newest
```

## Objective (activation 4539 / next 4540), priority order
- **(a) Frontier advance v158 — ranks 3951–3975** — ONLY if now ≥ ≈2027-01-02T13:40:22Z. Follow the v157 procedure (`scripts/advance_frontier_v157.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v157 known-id union = **3050** known ids. Window items 25 (ranks 3951–3975); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v158.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V158`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (do not copy earlier activations).
  - Create `scripts/advance_frontier_v158.py` with v158 constants: window 3951–3975, prior artifact V157, known-id reconstruction over v1–v157. Do not reuse the v157 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; no self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3975, next batch 3976–4000, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above. v157 was EXECUTED at activation 4529 (2027-01-02T10:10:22.736183Z); activations 4530–4538 are NO-OP (2027-01-02T10:11:01Z–10:23:55Z). Next gate: v159 at/after ≈T+3.5 h for ranks 3976–4000 after v158 executes at time T.

## Do NOT re-run completed work
Frontier advances v1–v157 (including v150–v157); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 324 cells / 18 passed at activation 4488 (v151 delivery); re-run the full suite only when a deliverable is produced or code/test/config changes.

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
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 3950 (v157, created 2027-01-02T10:10:22.736183Z; next batch 3951–3975 after v157; v158 gate ≈2027-01-02T13:40:22Z, not met at activations 4530–4538 on 2027-01-02T10:11:01Z–10:23:55Z). Source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,520 at v149, 12,765 at v150, 12,852 at v151, 12,738 at v152, 12,179 at v153, 11,759 at v154, 11,576 at v155, 11,610 at v156, 11,681 at v157). v115 file-hash discrepancy was **resolved** at activation 4491. v83 file-hash discrepancy was resolved at activation 3994. v117/v118 hash flags documented as handoff-text outliers.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
EOF