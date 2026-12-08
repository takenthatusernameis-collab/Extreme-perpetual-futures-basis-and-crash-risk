# Agent task message (EBCR-001) — activation 3653

## Read first (required)
- `research_state/agent_handoff.md` — activation 3652 (NO-OP; clock gate not met) → activation 3653.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v71 at 2026-12-08T07:58:16Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v72 (ranks 1801–1825) is NOT actionable before ≈2026-12-08T11:28:16Z.**
- If `date -u` is **before** 2026-12-08T11:28:16Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll.

## Cheap check (only something to run if not yet due)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state; a checkpoint of only handoff/task-message files is state-neutral
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v71.json   # expect 58ed640e301c74003509c80bb7be0518b188ead39851527388f55a441b4cfebd
```

## Objective (activation 3653), priority order
- **(a) Frontier advance v72 — ranks 1801–1825** — ONLY if now ≥ ≈2026-12-08T11:28:16Z. Follow the v71 procedure: fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v71 observed-id union = 1515 known ids), write `research_state/universe_frontier_advance_v72.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V72`, status `rank_unverified_discovery_only`. Cursor → `discovered_id_count`, `top_rank_covered` 1825, next batch 1826–1850. Record both hashes externally in the handoff; do not store self-referential hash fields. Note: at v71 the source reported `ranked_items_in_response` (rank≥1) = 11,638 vs 11,507 at v70 (total 63,016); re-check and record the ranked count each retrieval.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v71; candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 11 passed at activation 3648; re-run only when code/test/config changes.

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
.venv/bin/python -m pytest -q tests                                                # expect 11 passed
git diff --check
```

## Verified baseline (activation 3652, 2026-12-08T08:36:08Z)
- Clock: v71 delivered (activation 3648); v72 gate ≈2026-12-08T11:28:16Z.
- State: config `753d9357…`; git status clean (only handoff/task-message + new `universe_frontier_advance_v71.json` untracked); git diff --check exit 0; frontier v71 sha256 `58ed640e301c74003509c80bb7be0518b188ead39851527388f55a441b4cfebd`; v72 artifact absent (expected).
- Frontier v71: cursor `discovered_id_count` 1515, `top_rank_covered` 1800, next batch 1801–1825, `rank_frontier_exhausted` false; source `https://api.coinpaprika.com/v1/coins`, 63,016 total / 11,638 ranked (rank ≥ 1) at this retrieval; window 1776–1800 fully populated (25/25), 24 net-new, 1 duplicate (`ibgt-infrared-bgt` rank 1787 — already in v68), 2 symbol collisions (DAO vs `dao-dao-maker-token` from v39; ME vs `me-magic-eden` from v37).
- Tests: **11 passed** at activation 3648; grid manifest 324 cells / `config_sha256 55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 1800 (no tight polling; cooldown until ≈2026-12-08T11:28:16Z); source `ranked_items_in_response` count varies between retrievals (62,784 at v38 → 11,426 at v39 → 11,507 at v70 → 11,638 at v71) and must be recorded per retrieval.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
EOF
echo done