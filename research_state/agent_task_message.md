# Initial task message — activation 4287 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4286** completion record (2026-12-25T20:56:07Z), classified NO-OP. The first-line header now reads activation 4286.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` and `resumable-research-operations` before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v128 at 2026-12-25T20:49:15.473890Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v129 (ranks 3226–3250) is actionable at/after ≈2026-12-26T00:19:15Z.**
- If `date -u` is **at/after** ≈2026-12-26T00:19:15Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-26T00:19:15Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no durable_state_upkeep artifact, no manifest regeneration, no pytest rerun, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit. Record activation 4287 pending.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v129 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Current state at activation 4286 (2026-12-25T20:56:07Z)
- v128 EXECUTED at activation 4283; v129 not executed. v128 cursor `discovered_id_count` 2617 / `top_rank_covered` 3225 / next batch 3226–3250 / `rank_frontier_exhausted` false.
- v128 artifact sha256 `93085a3f0e21ee83c88e7432ecf5561f7a555fd38d47927d6e821669f160f29b`; script sha256 `35c49cafeb2000ecdfd7bacdc38a1fafe7e5c66efbed714b1cfafb64ef2614b1`.
- Activations 4284, 4285 and 4286 were NO-OPs before the gate: no CoinPaprika probe, no frontier artifact, no upkeep artifact, no commit.
- Full gates last verified at activation 4283: 324 cells / 18 passed.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v128.json  # expect 93085a3f0e21ee83c88e7432ecf5561f7a555fd38d47927d6e821669f160f29b
sha256sum scripts/advance_frontier_v128.py  # expect 35c49cafeb2000ecdfd7bacdc38a1fafe7e5c66efbed714b1cfafb64ef2614b1
ls research_state/universe_frontier_advance_v129.json        # expect absent before execution
ls scripts/advance_frontier_v129.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v128 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v128 script is newest
```

## Objective (activation 4287), priority order
- **(a) Frontier advance v129 — ranks 3226–3250** — ONLY if now ≥ ≈2026-12-26T00:19:15Z. Follow the v128 procedure (`scripts/advance_frontier_v128.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response` (11,878 at v128; counts vary per retrieval).
  - Dedup against the reconstructed v1–v128 known-id union = **2617** known ids. Window items 25 (ranks 3226–3250); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v129.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V129`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4287 if executed; do not copy 4283).
  - Create `scripts/advance_frontier_v129.py` with v129 constants: window 3226–3250, prior artifact V128, known-id reconstruction over v1–v128. Do not reuse the v128 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. For v129, record the on-disk file hash externally in the handoff; do not store self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count`, `top_rank_covered` 3250, next batch 3251–3275, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v128 (including v128); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified at activation 4283: 324 cells / 18 passed; re-run the full suite only when a deliverable is produced or code/test/config changes.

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

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
(End of task)