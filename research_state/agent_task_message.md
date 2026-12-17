# Agent task message (EBCR-001) — activation 3934

## Read first (required)
- `research_state/agent_handoff.md` — activation 3933 completion record appended (2026-12-17T20:07:57Z). See also `research_state/agent_task_message.md` (activation 3933, prior task).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v93 at 2026-12-17T16:41:40.472282Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v94 (ranks 2351–2375) is actionable at/after ≈2026-12-17T20:11:40Z.**
- If `date -u` is **at/after** ≈2026-12-17T20:11:40Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-17T20:11:40Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v94 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state apart from handoff/task-message updates, if uncommitted
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v93.json  # expect 9deaae146da3a08d256145460c76a232e4e8375420dfde2c6b1a2646d795521f
ls research_state/universe_frontier_advance_v94.json         # expect absent before execution
ls scripts/advance_frontier_v94.py                           # expect absent before execution (create only on execution)
```

## Objective (activation 3934), priority order
- **(a) Frontier advance v94 — ranks 2351–2375** — ONLY if now ≥ ≈2026-12-17T20:11:40Z. Follow the v93 procedure (`scripts/advance_frontier_v93.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v93 observed-id union = 1962 known ids), write `research_state/universe_frontier_advance_v94.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V94`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (not hard-coded to 3934 if a later activation executes). Cursor → `discovered_id_count`, `top_rank_covered` 2375, next batch 2376–2400. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (12780 at v93; counts vary per retrieval).
- Create `scripts/advance_frontier_v94.py` (new script with v94 constants: window 2351–2375, prior artifact V93, known-id reconstruction over v1–v93). Do not reuse the v93 script's hardcoded v93 output path or activation number.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v93; candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 3916 (and re-run at activation 3919); re-run only when a deliverable is produced or code/test/config changes.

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

## Verified baseline (activation 3933, 2026-12-17T20:07:57Z)
- Clock: v93 delivered (activation 3916); v94 actionable at ≈2026-12-17T20:11:40Z. Gate NOT met at 20:07:57Z (~4 m remaining); NO-OP completed (cheap checks only). No CoinPaprika probe performed for v94.
- State: config `753d9357…`; `git status` clean before handoff/task-message update; `git diff --check` exit 0; frontier v93 sha256 `9deaae146da3a08d256145460c76a232e4e8375420dfde2c6b1a2646d795521f`, response_sha256 `b4be30343d47d4aa85feb63234b79d32608821deeba1be464f438898cf8ea51b`, ranked_items 12780; v93 cursor `discovered_id_count` 1962 / `top_rank_covered` 2350 / next batch 2351–2375 / `rank_frontier_exhausted` false (re-read from the artifact); v94 artifact and `scripts/advance_frontier_v94.py` absent (expected).
- Full gates not re-run at activation 3933 per v1.1 addendum (no code/test/config/frontier change); last verified at activation 3916: 324 cells / 18 passed; pytest re-check at activation 3919: 18 passed. No frozen edit, no frontier artifact, no commit. Do not commit unless explicitly asked.
- The operator explicitly requested this handoff/task-message update; the handoff records activation 3933 and this message is the initial task for 3934.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 2350 (no tight polling; v94 actionable at ≈2026-12-17T20:11:40Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,698 at v92, 12,780 at v93); v83 file-hash discrepancy (committed `d8a0bb7c…` vs baseline `97ecea33…` recorded at activation 3796) remains flagged for reconciliation without editing the frozen artifact.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.

(End of file)