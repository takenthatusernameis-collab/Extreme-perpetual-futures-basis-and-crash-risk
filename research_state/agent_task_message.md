# Agent task message (EBCR-001) — activation 4092

## Read first (required)
- `research_state/agent_handoff.md` — activation 4091 completion record appended (2026-12-20T19:54:24Z). See also `research_state/agent_task_message.md` (activation 4091, prior task).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v108 at 2026-12-20T19:38:22.706161Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v109 (ranks 2726–2750) is actionable at/after ≈2026-12-20T23:08:22Z.**
- If `date -u` is **at/after** ≈2026-12-20T23:08:22Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-20T23:08:22Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v109 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from this task-message update (v108 artifact/script tracked and committed)
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v108.json  # expect 993e3eacf5bc49e1eaa3dc2ff63febb807725dc2a3b62145312a41cb33eb05a3
sha256sum scripts/advance_frontier_v108.py                  # expect 31f7b85a45376db8b08784638ef227bd66489e991508d69c53f7dbe40a5ff1e2
ls research_state/universe_frontier_advance_v109.json        # expect absent before execution
ls scripts/advance_frontier_v109.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -3   # confirm v108 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -3                     # confirm v108 script is newest
```

## Objective (activation 4092), priority order
- **(a) Frontier advance v109 — ranks 2726–2750** — ONLY if now ≥ ≈2026-12-20T23:08:22Z. Follow the v108 procedure (`scripts/advance_frontier_v108.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v108 observed-id union = 2254 known ids), write `research_state/universe_frontier_advance_v109.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V109`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (not hard-coded to 4092 if a later activation executes). Cursor → `discovered_id_count`, `top_rank_covered` 2750, next batch 2751–2775. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (11,103 at v108; counts vary per retrieval).
- Create `scripts/advance_frontier_v109.py` (new script with v109 constants: window 2726–2750, prior artifact V108, known-id reconstruction over v1–v108). Do not reuse the v108 script's hardcoded v108 output path or activation number.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available. The v83 file-hash discrepancy is resolved (activation 3994, `research_state/v83_hash_reconciliation_v1.json`); do not re-litigate it unless new evidence appears.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v108 (including v108); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 4082 (deliverable produced); re-run the full suite only when a deliverable is produced or code/test/config changes.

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

## Verified baseline (activation 4091, 2026-12-20T19:54:24Z)
- Clock: v108 delivered (activation 4082, 2026-12-20T19:38:22Z); v109 actionable at ≈2026-12-20T23:08:22Z. Gate NOT met at activation 4091; v109 not executed; NO-OP before then.
- State: config `753d9357…`; `git status --short --untracked-files=all` clean before this task-message update (HEAD `9fa43835`, checkpoint 2026-12-20T19:49:23Z, is latest; supersedes `75f395ec`); `git diff --check` exit 0; v108 artifact sha256 `993e3eacf5bc49e1eaa3dc2ff63febb807725dc2a3b62145312a41cb33eb05a3`, v108 script sha256 `31f7b85a45376db8b08784638ef227bd66489e991508d69c53f7dbe40a5ff1e2`; v108 cursor `discovered_id_count` 2254 / `top_rank_covered` 2725 / next batch 2726–2750 / `rank_frontier_exhausted` false; v109 artifact and `scripts/advance_frontier_v109.py` absent (expected); v108 confirmed newest (`ls … | sort -V | tail -3`).
- Full gates last verified at activation 4082: manifest 324 cells / config_sha256 `55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`; pytest 18 passed; `git diff --check` exit 0. Spot checks this activation (4091): manifest regeneration → 324 cells, same config_sha256; pytest 18 passed; `git diff --check` exit 0; v108 hashes match; v109 artifacts absent.
- If this message is executed by a later activation (not 4092), set `task_activation` to that executing activation and update the baseline/next-task fields accordingly; do not re-run v109 work already delivered.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 2725 (no tight polling; v109 gate ≈2026-12-20T23:08:22Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,587 at v101, 12,596 at v102, 12,443 at v103, 12,129 at v104, 11,530 at v105, 11,137 at v106, 11,144 at v107, 11,103 at v108); v83 file-hash discrepancy RESOLVED at activation 3994 (see `research_state/v83_hash_reconciliation_v1.json`, sha256 `8c0dcfb8…`; on-disk `d8a0bb7c…` vs serialization `97ecea33…`; no frozen edits).

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
