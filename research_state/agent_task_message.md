# Agent task message (EBCR-001) — activation 3779

## Read first (required)
- `research_state/agent_handoff.md` — activation 3778 completion record appended at end of file (2026-12-12T23:54:35Z). See also `research_state/agent_task_message.md` (activation 3779, this file).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v81 at 2026-12-12T23:38:45Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v82 (ranks 2051–2075) is NOT actionable before ≈2026-12-13T03:08:45Z.**
- If `date -u` is **before** 2026-12-13T03:08:45Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit. Do not wait or tight-poll for the gate to open within the same activation.
- If `date -u` is **at/after** ≈2026-12-13T03:08:45Z: gate is met — proceed to objective (a) below.

## Cheap check (only something to run if not yet due)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state apart from handoff/task-message updates, if uncommitted
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v81.json   # expect 8e786f295ed17b484c41d62a752f16095aba3aaf7ccf7b0ec5b7859b87a3f7f4
```

## Objective (activation 3779), priority order
- **(a) Frontier advance v82 — ranks 2051–2075** — ONLY if now ≥ ≈2026-12-13T03:08:45Z. Follow the v81 procedure (`scripts/advance_frontier_v81.py` as template): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v81 observed-id union = 1728 known ids), write `research_state/universe_frontier_advance_v82.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V82`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (3779 if this activation executes it). Cursor → `discovered_id_count`, `top_rank_covered` 2075, next batch 2076–2100. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v81; candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 3776; re-run only when code/test/config changes.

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

## Verified baseline (activation 3778, 2026-12-12T23:54:35Z)
- Activation 3778: NO-OP — clock gate NOT met (2026-12-12T23:52:02Z–23:54:35Z < ≈2026-12-13T03:08:45Z, ~3 h 15 m remaining). No CoinPaprika probe, no v82 artifact. Cheap checks passed: config `753d9357…`; git status clean before handoff/task-message update; `git diff --check` exit 0; frontier v81 sha256 `8e786f295ed17b484c41d62a752f16095aba3aaf7ccf7b0ec5b7859b87a3f7f4`; v82 artifact absent (expected).
- Frontier advance v81 (last executed, activation 3776): fresh CoinPaprika `/v1/coins` retrieval at 2026-12-12T23:38:45.949320Z, HTTP 200. response_sha256 `472aed0f83bee76a568e4d1156aaa5fcd3fce946ce80a9b858536cb2bd6a7c14`; total_items_in_response 63080; ranked_items_in_response 11321. Known-id union reconstructed v1–v80 = 1705 ids. Window 2026–2050 fully populated 25/25; net_new_candidates 23; duplicates_skipped_count 2; symbol_collisions 0.
- Cursor: `discovered_id_count` 1728, `top_rank_covered` 2050, next batch 2051–2075, `rank_frontier_exhausted` false.
- Artifact: `research_state/universe_frontier_advance_v81.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V81`, status `rank_unverified_discovery_only`, task_activation 3776. Artifact file sha256 `8e786f295ed17b484c41d62a752f16095aba3aaf7ccf7b0ec5b7859b87a3f7f4`.
- Tests: **18 passed** at activation 3776; grid manifest 324 cells / `config_sha256 55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 2050 (no tight polling; cooldown until ≈2026-12-13T03:08:45Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,424 at v79, 11,798 at v80, 11,321 at v81).

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
