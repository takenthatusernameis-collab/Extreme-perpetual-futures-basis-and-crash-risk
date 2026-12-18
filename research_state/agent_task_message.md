# Agent task message (EBCR-001) — activation 3969

## Read first (required)
- `research_state/agent_handoff.md` — activation 3968 completion record appended (2026-12-18T04:09:44Z). See also `research_state/agent_task_message.md` (activation 3968, prior task).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v96 at 2026-12-18T03:51:48.664342Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v97 (ranks 2426–2450) is actionable at/after ≈2026-12-18T07:21:48Z.**
- If `date -u` is **at/after** ≈2026-12-18T07:21:48Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-18T07:21:48Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v97 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state apart from handoff/task-message updates, if uncommitted
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v96.json  # expect 5296a7b0c89fc780c388ad4633f26dd785e99504902a8efc4c5097310222ed5d
ls research_state/universe_frontier_advance_v97.json         # expect absent before execution
ls scripts/advance_frontier_v97.py                           # expect absent before execution (create only on execution)
```

## Objective (activation 3969), priority order
- **(a) Frontier advance v97 — ranks 2426–2450** — ONLY if now ≥ ≈2026-12-18T07:21:48Z. Follow the v96 procedure (`scripts/advance_frontier_v96.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v96 observed-id union = 2027 known ids), write `research_state/universe_frontier_advance_v97.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V97`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (not hard-coded to 3969 if a later activation executes). Cursor → `discovered_id_count`, `top_rank_covered` 2450, next batch 2451–2475. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (12254 at v96; counts vary per retrieval).
- Create `scripts/advance_frontier_v97.py` (new script with v97 constants: window 2426–2450, prior artifact V96, known-id reconstruction over v1–v96). Do not reuse the v96 script's hardcoded v96 output path or activation number.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v96 (including v96); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 3916 (and re-check at activation 3919) and at activation 3951 (deliverable produced), at activation 3961 (deliverable produced), and at activation 3968 (quick re-check); re-run the full suite only when a deliverable is produced or code/test/config changes.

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

## Verified baseline (activation 3968, 2026-12-18T04:09:44Z)
- Clock: v96 delivered (activation 3961); v97 actionable at ≈2026-12-18T07:21:48Z. Activation 3968 checked the gate first (NOT met) and was NO-OP apart from the operator-requested handoff/task-message update.
- State: config `753d9357…`; `git status` clean (no output apart from handoff/task-message update); `git diff --check` exit 0; frontier v96 sha256 `5296a7b0c89fc780c388ad4633f26dd785e99504902a8efc4c5097310222ed5d`, response_sha256 `0d1414ed8050ed2f8783de989e9fefb821859b37eb8ac9f30cf8d968d211a2c5`, ranked_items 12254; v96 cursor `discovered_id_count` 2027 / `top_rank_covered` 2425 / next batch 2426–2450 / `rank_frontier_exhausted` false (re-read from the artifact's `cursor`); v97 artifact and `scripts/advance_frontier_v97.py` absent (expected).
- Full gates run at activation 3961 (deliverable produced): manifest 324 cells / config_sha256 `55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`; pytest 18 passed; `git diff --check` exit 0. Quick pytest re-check at activation 3968 returned 18 passed. No frozen edit, no frontier artifact from prior work, no commit. Do not commit unless explicitly asked.
- The operator explicitly requested this handoff/task-message update; the handoff records activation 3968 and this message is the initial task for 3969.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 2425 (no tight polling; v97 gate ≈2026-12-18T07:21:48Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,780 at v93, 12,803 at v94, 12,452 at v95, 12,254 at v96); v83 file-hash discrepancy (committed `d8a0bb7c…` vs baseline `97ecea33…` recorded at activation 3796) remains flagged for reconciliation without editing the frozen artifact.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.