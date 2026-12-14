# Agent task message (EBCR-001) — activation 3832

## Read first (required)
- `research_state/agent_handoff.md` — activation 3831 completion record appended at tail (2026-12-14T17:00:19Z). See also `research_state/agent_task_message.md` (activation 3831, prior task).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v86 at 2026-12-14T16:34:07.607799Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v87 (ranks 2176–2200) is NOT actionable before ≈2026-12-14T20:04:07Z**.
- If `date -u` is **at/after** ≈2026-12-14T20:04:07Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** 2026-12-14T20:04:07Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.

## Cheap check (only something to run if not yet due)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean research state apart from handoff/task-message updates, if uncommitted
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v86.json   # expect 0242232df96536ceba1564ff4c67f7f455cb46a0ef22ec942923d778feafd6cc
ls research_state/universe_frontier_advance_v87.json         # expect absent before execution
ls scripts/advance_frontier_v87.py                             # expect absent before execution (create only on execution)
```

## Objective (activation 3832), priority order
- **(a) Frontier advance v87 — ranks 2176–2200** — ONLY if now ≥ ≈2026-12-14T20:04:07Z. Follow the v86 procedure (`scripts/advance_frontier_v86.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v86 observed-id union = 1827 known ids), write `research_state/universe_frontier_advance_v87.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V87`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (not hard-coded to 3832 if a later activation executes). Cursor → `discovered_id_count`, `top_rank_covered` 2200, next batch 2201–2225. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v86; candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 3828; re-run only when a deliverable is produced or code/test/config changes.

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

## Verified baseline (activation 3828, 2026-12-14T16:34:07.607799Z)
- Clock: v86 delivered (activation 3828); v87 gate ≈2026-12-14T20:04:07Z (v86 retrieval 2026-12-14T16:34:07Z; cooldown ≈3.5 h). Activations 3829, 3830 and 3831 were NO-OPs before the gate (3831 at 2026-12-14T17:00:19Z, ~3 h 4 m remaining); no probe, no artifact.
- State: config `753d9357…`; git status clean before handoff/task-message update apart from new v86 script/artifact; git diff --check exit 0; frontier v86 sha256 observed `0242232df96536ceba1564ff4c67f7f455cb46a0ef22ec942923d778feafd6cc`; v87 artifact and `scripts/advance_frontier_v87.py` absent (expected).
- Frontier v86: cursor `discovered_id_count` 1827, `top_rank_covered` 2175, next batch 2176–2200, `rank_frontier_exhausted` false; source `https://api.coinpaprika.com/v1/coins`, 63,091 total / 11,300 ranked (rank ≥ 1) at this retrieval; window 2151–2175 fully populated 25/25; net_new_candidates 19; duplicates_skipped_count 6; symbol_collisions 0.
- New v86 candidates (19): gel-gelato (2152), tale-promptale-ai (2154), peezy-young-peezy-aka-pepe (2155), az-azbit (2156), gotti-gotti-token (2158), syp-sypool (2160), monkephone-monke-phone (2161), drugs-big-pharmai (2162), ifr-inferium-ai (2163), kumaneene-kumaneene (2164), shiro-longcat (2165), w3gg-w3gg (2166), captcha-captcha-captchasocial (2167), kas-wrapped-kaspa (2168), nftx-nftx (2169), bnbguy-bnbguy (2170), satfi-satfi (2172), tokito-tokito (2173), pgen-polygen (2174). Duplicates skipped (6): ko-kyuzo39s-friends (2151), wepeople-constitutiondao-wormhole (2153), dgi-defi-growth-index (2157), forky1-forky (2159), bunny-pancake-bunny (2171), nord-nord-finance (2175).
- Artifact `research_state/universe_frontier_advance_v86.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V86`, status `rank_unverified_discovery_only`, task_activation 3828; response_sha256 `b3393ca9e5daa0e157100e36858e001891c6fc98d1a5b48938d4b1dbfe1c9284`; artifact file sha256 `0242232df96536ceba1564ff4c67f7f455cb46a0ef22ec942923d778feafd6cc`; indent content sha256 `7e0f0ef559810eeb38253aa7bbccf0c6dca2617d87b9ae708a77e6bc88da65f3`; compact content sha256 `57dddca3efe3c4baced1ba9f4a35de3fe8df86ce9dc59e0eff694b8508a29f0f`.
- Required checks passed: grid manifest 324 cells / config_sha256 `55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`; `.venv/bin/python -m pytest -q tests` 18 passed; `git diff --check` exit 0.
- State unchanged otherwise (no frozen edit). No commit unless explicitly asked.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 2175 (no tight polling; cooldown until ≈2026-12-14T20:04:07Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (11,199 at v85, 11,300 at v86); v83 file-hash discrepancy (committed `d8a0bb7c…` vs baseline `97ecea33…` recorded at activation 3796) remains flagged for reconciliation without editing the frozen artifact.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
" filePath">
research_state/agent_task_message.md