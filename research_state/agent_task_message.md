# Initial task message — activation 4515 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4513** completion record (2027-01-01T23:00:02Z): **NO-OP** per v1.1 addendum — v156 clock gate not met and all relevant identities unchanged. The last executed frontier advance remains **v155** (ranks 3876–3900, activation 4510, created 2027-01-01T22:56:04.622062Z). Cursor `discovered_id_count` 3027 / `top_rank_covered` 3900 / next batch 3901–3925 / `rank_frontier_exhausted` false. v155 artifact on-disk sha256 `6afc8989d209ea48feb7885b38c9124f2788cadd8119d6d8fe35bac1922d1fc8`; v155 script sha256 `f1500d3fd3d8d18bc27f5e5a1eb78d1002af317aad5d7980ec8da0fb5dc6b6ac`; v155 source response sha256 `4f2d5ffafe21b316a57f015fdc83f7ebc0c1199a8d28b999a4e6afa705acb1f0`, `total_items_in_response` 63185, `ranked_items_in_response` 11576, known ids before dedup 3011, window items 25, net new candidates 16, duplicates 9, symbol collisions 0. v154 hashes unchanged (`4e4eea8d…` / `aae8be67…`). v156 artifact/script absent. v115 reconciliation recorded in `research_state/v115_hash_reconciliation_v1.json`.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v155 at 2027-01-01T22:56:04.622062Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v156 (ranks 3901–3925) is actionable at/after ≈2027-01-02T02:26:04Z** (v155 retrieval + ≈3.5 h).
- If `date -u` is **at/after** ≈2027-01-02T02:26:04Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2027-01-02T02:26:04Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no durable_state_upkeep artifact, no manifest regeneration, no pytest rerun, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v156 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly (if v156 exists, the next window is v157, ranks 3926–3950, with gate = v156 retrieval + ≈3.5 h).

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v155.json   # expect 6afc8989d209ea48feb7885b38c9124f2788cadd8119d6d8fe35bac1922d1fc8
sha256sum scripts/advance_frontier_v155.py                    # expect f1500d3fd3d8d18bc27f5e5a1eb78d1002af317aad5d7980ec8da0fb5dc6b6ac
ls research_state/universe_frontier_advance_v156.json        # expect absent before execution
ls scripts/advance_frontier_v156.py                          # expect absent before execution (create only on execution)
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v155.json')); print(d['cursor'])"  # expect 3027 / 3900 / 3901-3925 / false
python3 -c "import json; d=json.load(open('research_state/hypothesis_registry.json')); print(d['next_hypothesis_sequence'])"  # expect 5
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v155 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v155 script is newest
```

## Objective (activation 4515 / next 4516), priority order
- **(a) Frontier advance v156 — ranks 3901–3925** — ONLY if now ≥ ≈2027-01-02T02:26:04Z. Follow the v155 procedure (`scripts/advance_frontier_v155.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v155 known-id union = **3027** known ids. Window items 25 (ranks 3901–3925); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v156.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V156`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4515 if executed; do not copy earlier activations).
  - Create `scripts/advance_frontier_v156.py` with v156 constants: window 3901–3925, prior artifact V155, known-id reconstruction over v1–v155. Do not reuse the v155 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; no self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3925, next batch 3926–3950, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above. v153 was EXECUTED at activation 4498 (2027-01-01T09:48:28.846265Z); activations 4499–4503 are NO-OP (2027-01-01T09:49:14Z–09:59:44Z); v154 was EXECUTED at activation 4504 (2027-01-01T17:48:02.937319Z); activations 4505–4509 were NO-OP; v155 was EXECUTED at activation 4510 (2027-01-01T22:56:04.622062Z); activation 4511 was NO-OP at 2027-01-01T22:56:41Z; activation 4512 was NO-OP at 2027-01-01T22:57:27Z; activation 4513 was NO-OP at 2027-01-01T23:00:02Z. Next gate: v156 at/after ≈2027-01-02T02:26:04Z.

## Do NOT re-run completed work
Frontier advances v1–v155 (including v150–v155); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 324 cells / 18 passed at activation 4488 (v151 delivery); re-run the full suite only when a deliverable is produced or code/test/config changes.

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
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 3900 (v155, created 2027-01-01T22:56:04.622062Z; next batch 3901–3925 after v155; v156 gate ≈2027-01-02T02:26:04Z, not met at activations 4511 on 2027-01-01T22:56:41Z, 4512 on 2027-01-01T22:57:27Z, or 4513 on 2027-01-01T23:00:02Z). Source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,520 at v149, 12,765 at v150, 12,852 at v151, 12,738 at v152, 12,179 at v153, 11,759 at v154, 11,576 at v155).

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
