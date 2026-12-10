# Agent task message (EBCR-001) — activation 3712

## Read first (required)
- `research_state/agent_handoff.md` — activation 3710 (frontier advance v76 COMPLETE) → activation 3711 (NO-OP; clock gate not met) → activation 3712 pending.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v76 at 2026-12-10T11:18:34Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v77 (ranks 1926–1950) is NOT actionable before ≈2026-12-10T14:48:34Z.**
- If `date -u` is **before** 2026-12-10T14:48:34Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll.

## Cheap check (only something to run if not yet due)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state; a checkpoint of only handoff/task-message files is state-neutral
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v74.json   # expect 3891bd6e505af773b9cfa58c3bbc523e0c291629cb55df84d1e97dcee159bbd3
sha256sum research_state/universe_frontier_advance_v75.json   # expect e5abaef0aee453afcc4a23f39a2fff806d0a7972ecc3a9b7326ec2c0d138c06c
sha256sum research_state/universe_frontier_advance_v76.json   # expect 018530bff8f1f3a253bf3efb186b7932075053490b3b75925b7d0227e50a9717
```

## Objective (activation 3712), priority order
- **(a) Frontier advance v77 — ranks 1926–1950** — ONLY if now ≥ ≈2026-12-10T14:48:34Z. Follow the v76 procedure (`scripts/advance_frontier_v76.py` adapted): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v76 observed-id union = 1622 known ids), write `research_state/universe_frontier_advance_v77.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V77`, status `rank_unverified_discovery_only`. Cursor → `discovered_id_count`, `top_rank_covered` 1950, next batch 1951–1975. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (12,022 at v76).
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v76; candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 3710; re-run only when code/test/config changes.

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

## Verified baseline (activation 3710, 2026-12-10T11:18:34Z)
- Clock: v76 delivered (activation 3710); v77 gate ≈2026-12-10T14:48:34Z.
- State: config `753d9357…`; git status clean (no output) before this handoff/task-message update; git diff --check exit 0; frontier v74 sha256 `3891bd6e505af773b9cfa58c3bbc523e0c291629cb55df84d1e97dcee159bbd3` (compact content sha256 `6799936920a17bf37ac7d0c2010e6e157adf0d5302ab7c5f0b7cafad6beb66ba`); frontier v75 sha256 `e5abaef0aee453afcc4a23f39a2fff806d0a7972ecc3a9b7326ec2c0d138c06c` (compact content sha256 `a722b28ee7b0de90e406b6ff67631193b17dd8ea8f188f8dd724a71413582f45`); frontier v76 sha256 `018530bff8f1f3a253bf3efb186b7932075053490b3b75925b7d0227e50a9717` (compact content sha256 `6e82c92bd9511a22f39d22568a8231a26ad631e78fa53644438362062565deb9`); v77 artifact absent (expected).
- Frontier v76: cursor `discovered_id_count` 1622, `top_rank_covered` 1925, next batch 1926–1950, `rank_frontier_exhausted` false; source `https://api.coinpaprika.com/v1/coins`, 63,038 total / 12,022 ranked (rank ≥ 1) at this retrieval; window 1901–1925 fully populated (25/25), 20 net-new, 5 duplicates (`fanc-fanc` rank 1903, `nomai-nomai` rank 1904, `compasssol-solana-compass-staked-sol` rank 1912, `wadu-wadu` rank 1920, `sanwch-ask-the-sandwich-by-virtuals` rank 1924), 0 symbol collisions.
- Tests: **18 passed** at activation 3710; grid manifest 324 cells / `config_sha256 55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 1925 (no tight polling; cooldown until ≈2026-12-10T14:48:34Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
EOF
