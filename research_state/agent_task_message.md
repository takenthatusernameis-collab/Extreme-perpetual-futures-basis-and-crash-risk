# Agent task message (EBCR-001) — activation 3952

## Read first (required)
- `research_state/agent_handoff.md` — activation 3951 completion record appended (2026-12-17T23:57:28Z), plus a current-state/next-task block. See also `research_state/agent_task_message.md` (activation 3951, prior task).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v95 at 2026-12-17T23:57:00.344396Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v96 (ranks 2401–2425) is actionable at/after ≈2026-12-18T03:27:00Z.**
- If `date -u` is **at/after** ≈2026-12-18T03:27:00Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-18T03:27:00Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v96 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state apart from handoff/task-message updates, if uncommitted
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v95.json  # expect 70a39e70dc9b08f5ce698714402809300ce5d971433e6041fed64653a0d14f5a
ls research_state/universe_frontier_advance_v96.json         # expect absent before execution
ls scripts/advance_frontier_v96.py                           # expect absent before execution (create only on execution)
```

## Objective (activation 3952), priority order
- **(a) Frontier advance v96 — ranks 2401–2425** — ONLY if now ≥ ≈2026-12-18T03:27:00Z. Follow the v95 procedure (`scripts/advance_frontier_v95.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v95 observed-id union = 2006 known ids), write `research_state/universe_frontier_advance_v96.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V96`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (not hard-coded to 3952 if a later activation executes). Cursor → `discovered_id_count`, `top_rank_covered` 2425, next batch 2426–2450. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (12452 at v95; counts vary per retrieval).
- Create `scripts/advance_frontier_v96.py` (new script with v96 constants: window 2401–2425, prior artifact V95, known-id reconstruction over v1–v95). Do not reuse the v95 script's hardcoded v95 output path or activation number.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v95 (including v95); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 3916 (and re-check at activation 3919) and at activation 3951 (deliverable produced); re-run only when a deliverable is produced or code/test/config changes.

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

## Verified baseline (activation 3951, 2026-12-17T23:57:00Z)
- Clock: v95 delivered (activation 3951); v96 actionable at ≈2026-12-18T03:27:00Z.
- State: config `753d9357…`; `git status` showed only the two new untracked files before this message (`research_state/universe_frontier_advance_v95.json`, `scripts/advance_frontier_v95.py`); `git diff --check` exit 0; frontier v95 sha256 `70a39e70dc9b08f5ce698714402809300ce5d971433e6041fed64653a0d14f5a`, response_sha256 `2fed0f9b182616db5ab11a408e3671de0531eab8801ecdecdecd3487377fe90f`, ranked_items 12452; v95 cursor `discovered_id_count` 2006 / `top_rank_covered` 2400 / next batch 2401–2425 / `rank_frontier_exhausted` false (re-read from the artifact); v96 artifact and `scripts/advance_frontier_v96.py` absent (expected).
- Full gates run at activation 3951 (deliverable produced): manifest 324 cells / config_sha256 `55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`; pytest 18 passed; `git diff --check` exit 0. No frozen edit, no frontier artifact from prior work, no commit. Do not commit unless explicitly asked.
- The operator explicitly requested this handoff/task-message update; the handoff records activation 3951 and this message is the initial task for 3952.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 2400 (no tight polling; v96 actionable at ≈2026-12-18T03:27:00Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,780 at v93, 12,803 at v94, 12,452 at v95); v83 file-hash discrepancy (committed `d8a0bb7c…` vs baseline `97ecea33…` recorded at activation 3796) remains flagged for reconciliation without editing the frozen artifact.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.