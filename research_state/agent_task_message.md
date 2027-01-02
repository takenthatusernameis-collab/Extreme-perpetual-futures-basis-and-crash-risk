# Initial task message — activation 4529 (EBCR-001)

Prepared 2027-01-02T03:17Z by activation 4528.

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4528** completion record (2027-01-02T03:16:41Z): **NO-OP** per v1.1 addendum — v157 clock gate not met (≈3 h 17 m remaining at that check) and all relevant identities unchanged; only the handoff header, this record and the next task message were updated at operator request. The prior records are **Activation 4527** (2027-01-02T03:14:52Z), **Activation 4526** (2027-01-02T03:13:09Z), **Activation 4525** (2027-01-02T03:10:13Z), **Activation 4524** (2027-01-02T03:08:26Z) and **Activation 4523** (2027-01-02T03:06:31Z), all NO-OP for the same reason; earlier activations follow the same pattern. The last executed frontier advance remains **v156** (ranks 3901–3925, activation 4520, created 2027-01-02T03:03:48.992636Z). Cursor `discovered_id_count` 3040 / `top_rank_covered` 3925 / next batch 3926–3950 / `rank_frontier_exhausted` false. v156 artifact on-disk sha256 `d060dad3e051aaeea329ff3e21ae942cf54c2ff4b003b417481afabec25ca5c7` (compact content sha256 `705b019ef00ec0244ad957c88c7b7c5817e304d1187e308e7b4638ff42ef3932`); v156 script sha256 `78b7f22ee883facbf05d2aa9b787476cb76487bcbb47f525249a1112b0e73370`; v156 source response sha256 `826745df33065f88756b83b598d81b6c34886c89445c8dd806c53c36dd34519f`, `total_items_in_response` 63185, `ranked_items_in_response` 11610, known ids before dedup 3027, window items 25, net new candidates 13, duplicates 12, symbol collisions 0. v155 hashes unchanged (`6afc8989…` / `f1500d3f…`). v115 reconciliation recorded in `research_state/v115_hash_reconciliation_v1.json`.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v156 at 2027-01-02T03:03:48.992636Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v157 (ranks 3926–3950) is actionable at/after ≈2027-01-02T06:33:49Z** (v156 retrieval + ≈3.5 h).
- Activations 4521–4528 (2027-01-02T03:04:27Z–03:16:41Z) were all **before** the v157 gate; each classified NO-OP (operator-requested handoff/task-message update only; 4521–4524 and 4526–4528 at operator request, 4525 likewise).
- If `date -u` is **at/after** ≈2027-01-02T06:33:49Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2027-01-02T06:33:49Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no durable_state_upkeep artifact, no manifest regeneration, no pytest rerun, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v157 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v156.json   # expect d060dad3e051aaeea329ff3e21ae942cf54c2ff4b003b417481afabec25ca5c7
sha256sum scripts/advance_frontier_v156.py                    # expect 78b7f22ee883facbf05d2aa9b787476cb76487bcbb47f525249a1112b0e73370
ls research_state/universe_frontier_advance_v157.json        # expect absent before execution
ls scripts/advance_frontier_v157.py                          # expect absent before execution (create only on execution)
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v156.json')); print(d['cursor'])"  # expect 3040 / 3925 / 3926-3950 / false
python3 -c "import json; d=json.load(open('research_state/hypothesis_registry.json')); print(d['next_hypothesis_sequence'])"  # expect 5
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v156 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v156 script is newest
```

## Objective (activation 4529 / next 4529), priority order
- **(a) Frontier advance v157 — ranks 3926–3950** — ONLY if now ≥ ≈2027-01-02T06:33:49Z. Follow the v156 procedure (`scripts/advance_frontier_v156.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v156 known-id union = **3040** known ids. Window items 25 (ranks 3926–3950); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v157.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V157`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (do not copy earlier activations).
  - Create `scripts/advance_frontier_v157.py` with v157 constants: window 3926–3950, prior artifact V156, known-id reconstruction over v1–v156. Do not reuse the v156 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; no self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3950, next batch 3951–3975, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above. v153 was EXECUTED at activation 4498 (2027-01-01T09:48:28.846265Z); activations 4499–4503 are NO-OP; v154 was EXECUTED at activation 4504 (2027-01-01T17:48:02.937319Z); activations 4505–4509 were NO-OP; v155 was EXECUTED at activation 4510 (2027-01-01T22:56:04.622062Z); activations 4511–4520 were NO-OP; v156 was EXECUTED at activation 4520 (2027-01-02T03:03:48.992636Z); activations 4521–4528 were NO-OP (2027-01-02T03:04:27Z–03:16:41Z). Next gate: v157 at/after ≈2027-01-02T06:33:49Z (ranks 3926–3950; next batch 3951–3975 after v157). If v157 executes at time T, next gate v158 is at ≈T+3.5 h for ranks 3951–3975.

## Do NOT re-run completed work
Frontier advances v1–v156 (including v150–v156); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 324 cells / 18 passed at activation 4488 (v151 delivery); re-run the full suite only when a deliverable is produced or code/test/config changes.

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
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 3925 (v156, created 2027-01-02T03:03:48.992636Z; next batch 3926–3950 after v156; v157 gate ≈2027-01-02T06:33:49Z). Source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,520 at v149, 12,765 at v150, 12,852 at v151, 12,738 at v152, 12,179 at v153, 11,759 at v154, 11,576 at v155, 11,610 at v156). v115 file-hash discrepancy was **resolved** at activation 4491: the recorded hash `108148ba0ef86830d136772da2a639611a4c36bd97a8fa0be9bbb42658ebae94` is exactly `json.dumps(indent=2)` of the parsed artifact with no trailing newline, while the on-disk file is that content plus one trailing newline (`ce9cc3bf9da68a2d8809b8ae24cea1296be898c05cf8862dd7f804ea4f0aa43b`); git worktree/HEAD blob `add0d401ec467687aa23fe23baf1cc3bd2dd6bce` matches and the artifact is unchanged (see `research_state/v115_hash_reconciliation_v1.json`). v83 file-hash discrepancy was resolved at activation 3994 the same way. v117/v118 hash flags were documented as handoff-text outliers (on-disk and HEAD blob both `647ae10f…` for v117 and `32a77558…` for v118) without editing artifacts or the append-only log.

## Documentation note
The activation 4528 task message file cited Activation 4527 at 2027-01-02T03:13:09Z and omitted Activation 4526; the durable handoff shows 4526 at 03:13:09Z and 4527 at 03:14:52Z. This message restates the records correctly. The 4528 handoff record is authoritative and appended after 4527.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.