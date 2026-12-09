# Agent task message (EBCR-001) — activation 3676

## Read first (required)
- `research_state/agent_handoff.md` — activation 3654/3655 (NO-OP; clock gate not met) → activation 3655 (frontier advance v72 COMPLETE) → activation 3656 (v73 frontier advance pending; NO-OP) → activation 3657 (v73 frontier advance pending; NO-OP) → activation 3658 (v73 frontier advance pending; NO-OP) → activation 3659 (v73 frontier advance pending; NO-OP) → activation 3660 (v73 frontier advance pending; NO-OP) → activation 3661 (v73 frontier advance pending; NO-OP) → activation 3662 (v73 frontier advance pending; NO-OP) → activation 3663 (v73 frontier advance pending; NO-OP) → activation 3664 (v73 frontier advance pending) → activation 3665 → activation 3666 (v73 COMPLETE) → activation 3667 (v74 NO-OP) → activation 3668 (v74 NO-OP) → activation 3669 (v74 NO-OP) → activation 3670 (v74 NO-OP) → activation 3671 (v74 NO-OP) → activation 3672 (v74 NO-OP) → activation 3673 (v74 NO-OP) → activation 3674 (v74 NO-OP; gate NOT met) → activation 3675 (v74 NO-OP; gate NOT met).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v73 at 2026-12-09T04:25:45Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v74 (ranks 1851–1875) is NOT actionable before ≈2026-12-09T07:55:45Z.**
- If `date -u` is **before** 2026-12-09T07:55:45Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll.

## Cheap check (only something to run if not yet due)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state; a checkpoint of only handoff/task-message files is state-neutral
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v72.json   # expect 4303b461461056334ff960344d0908f90507f8aec48eed2379ba6d0528e9b97e
sha256sum research_state/universe_frontier_advance_v73.json   # expect 1da3fa3942866c6e35e84cdd0462f7ddd86bb4542bff3371f8876df161d9f59f
```

## Objective (activation 3676), priority order
- **(a) Frontier advance v74 — ranks 1851–1875** — ONLY if now ≥ ≈2026-12-09T07:55:45Z. Follow the v73 procedure: fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v73 observed-id union = 1558 known ids), write `research_state/universe_frontier_advance_v74.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V74`, status `rank_unverified_discovery_only`. Cursor → `discovered_id_count`, `top_rank_covered` 1875, next batch 1876–1900. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (11,526 at v73).
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v73; candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 3666; re-run only when code/test/config changes.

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

## Verified baseline (activation 3675, 2026-12-09T05:12:28Z)
- Clock: v73 delivered (activation 3666); v74 gate ≈2026-12-09T07:55:45Z.
- State: config `753d9357…`; git status clean (only handoff/task-message + new `universe_frontier_advance_v73.json` untracked); git diff --check exit 0; frontier v72 sha256 `4303b461461056334ff960344d0908f90507f8aec48eed2379ba6d0528e9b97e` (compact content sha256 `8efeb66068e8138db667bc46b57b2be45e996fab017d672c9794fa506ba93e14`); frontier v73 sha256 `1da3fa3942866c6e35e84cdd0462f7ddd86bb4542bff3371f8876df161d9f59f` (compact content sha256 `59c764a87882ed2a2c28c10c36e559e03f952f3cf7bc67b5892a9d50aa43ccd2`); v74 artifact absent (expected).
- Frontier v73: cursor `discovered_id_count` 1558, `top_rank_covered` 1850, next batch 1851–1875, `rank_frontier_exhausted` false; source `https://api.coinpaprika.com/v1/coins`, 63,022 total / 11,526 ranked (rank ≥ 1) at this retrieval; window 1826–1850 fully populated (25/25), 21 net-new, 4 duplicates (`tara-taraxa` rank 1829, `oort-oort` rank 1834, `ame-amepay` rank 1841, `compasssol-solana-compass-staked-sol` rank 1844), 1 symbol collision (`CA`: new `ca-caila` rank 1849 collides with existing `ca3-ca-htb`).
- Tests: **18 passed** at activation 3666; grid manifest 324 cells / `config_sha256 55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 1850 (no tight polling; cooldown until ≈2026-12-09T07:55:45Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
EOF
