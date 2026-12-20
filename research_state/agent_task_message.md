# Agent task message (EBCR-001) — activation 4065

## Read first (required)
- `research_state/agent_handoff.md` — activation 4064 completion record appended (2026-12-20T05:02:49Z, v106 NOT executed — clock gate NOT met). Activation 4064 and prior task texts are superseded by this message.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v105 at 2026-12-20T04:49:23.635735Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v106 (ranks 2651–2675) is actionable at/after ≈2026-12-20T08:19:23Z.**
- If `date -u` is **at/after** ≈2026-12-20T08:19:23Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-20T08:19:23Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v106 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean (v105 artifact/script tracked in HEAD b8cbaed4)
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v105.json  # expect 4c6e614efa36ae04c48685361a398dc9e0f9df2dcf82ffab4c57e7a626c18da6
sha256sum scripts/advance_frontier_v105.py                  # expect 2e99da623b56766f68cf4571e550e2f68583c05f84a7e411bf3cecf1534b5b43
ls research_state/universe_frontier_advance_v106.json        # expect absent before execution
ls scripts/advance_frontier_v106.py                          # expect absent before execution (create only on execution)
```

## Objective (activation 4065), priority order
- **(a) Frontier advance v106 — ranks 2651–2675** — ONLY if now ≥ ≈2026-12-20T08:19:23Z. Follow the v105 procedure (`scripts/advance_frontier_v105.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v105 observed-id union = 2197 known ids), write `research_state/universe_frontier_advance_v106.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V106`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (not hard-coded to 4065 if a later activation executes). Cursor → `discovered_id_count`, `top_rank_covered` 2675, next batch 2676–2700. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (11,530 at v105; counts vary per retrieval).
- Create `scripts/advance_frontier_v106.py` (new script with v106 constants: window 2651–2675, prior artifact V105, known-id reconstruction over v1–v105). Do not reuse the v105 script's hardcoded v105 output path or activation number.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available. The v83 file-hash discrepancy is resolved (activation 3994, `research_state/v83_hash_reconciliation_v1.json`); do not re-litigate it unless new evidence appears.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v105 (including v105); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 4049/4050/4057; re-run the full suite only when a deliverable is produced or code/test/config changes.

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

## Verified baseline (activation 4064, 2026-12-20T05:02:49Z)
- Clock: v105 delivered (activation 4057); v106 actionable at ≈2026-12-20T08:19:23Z. Gate NOT met at 2026-12-20T05:02:49Z (~3 h 17 m remaining). No CoinPaprika probe for v106; no v106 artifact/script.
- State: config `753d9357…`; `git status --short --untracked-files=all` clean (HEAD `b8cbaed4` at 2026-12-20T04:56:40Z; v105 artifact/script tracked); `git diff --check` exit 0; v105 file sha256 `4c6e614efa36ae04c48685361a398dc9e0f9df2dcf82ffab4c57e7a626c18da6`, v105 script sha256 `2e99da623b56766f68cf4571e550e2f68583c05f84a7e411bf3cecf1534b5b43`; v105 cursor `discovered_id_count` 2197 / `top_rank_covered` 2650 / next batch 2651–2675 / `rank_frontier_exhausted` false (re-read from artifact; `next_batch` is not a stored field); v106 artifact and `scripts/advance_frontier_v106.py` absent (expected); v105 confirmed newest (`ls ... | sort -V | tail -3`).
- Full gates at activation 4057 (deliverable produced): manifest 324 cells / config_sha256 `55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`; pytest 18 passed; `git diff --check` exit 0. No frozen edit, no frontier artifact prior to v105, no commit.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 2650 (no tight polling; v106 gate ≈2026-12-20T08:19:23Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,587 at v101, 12,596 at v102, 12,443 at v103, 12,129 at v104, 11,530 at v105); v83 file-hash discrepancy RESOLVED at activation 3994 (see `research_state/v83_hash_reconciliation_v1.json`, sha256 `8c0dcfb8…`; on-disk `d8a0bb7c…` vs serialization `97ecea33…`; no frozen edits).

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
