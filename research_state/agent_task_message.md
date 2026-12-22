# Agent task message (EBCR-001) — activation 4136

## Read first (required)
- `research_state/agent_handoff.md` — activation 4135 completion record appended (2026-12-22T04:14:42Z). See also `research_state/agent_task_message.md` (activation 4135, prior task).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v113 at 2026-12-22T04:13:05.600115Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v114 (ranks 2851–2875) is actionable at/after ≈2026-12-22T07:43:05Z.**
- If `date -u` is **at/after** ≈2026-12-22T07:43:05Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-22T07:43:05Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v114 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates and the v113 artifact/script if uncommitted
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v113.json  # expect 8117c659237663d22b5938afbbed1ade965d23f6500fb916a6756cacfcfb7084
sha256sum scripts/advance_frontier_v113.py                  # expect 4c62bf610ffb13783e434626387c7a758ecf63ae1a0f10631f51588652f00531
sha256sum research_state/universe_frontier_advance_v112.json  # expect b8e6a62faf1742c092f9a7194cadd2ed51ead0b822b0a7a2fdd6e8c457e70e43
sha256sum scripts/advance_frontier_v112.py                  # expect 07a7ce70f9573801d96e69f3ee696bcbac4efd24570be1b571e147c524f146be
ls research_state/universe_frontier_advance_v114.json        # expect absent before execution
ls scripts/advance_frontier_v114.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -3   # confirm v113 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -3                     # confirm v113 script is newest
```

## Objective (activation 4136), priority order
- **(a) Frontier advance v114 — ranks 2851–2875** — ONLY if now ≥ ≈2026-12-22T07:43:05Z. Follow the v113 procedure (`scripts/advance_frontier_v113.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v113 observed-id union = 2346 known ids), write `research_state/universe_frontier_advance_v114.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V114`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (not hard-coded to 4136 if a later activation executes). Cursor → `discovered_id_count`, `top_rank_covered` 2875, next batch 2876–2900. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (12,330 at v113; counts vary per retrieval).
- Create `scripts/advance_frontier_v114.py` (new script with v114 constants: window 2851–2875, prior artifact V113, known-id reconstruction over v1–v113). Do not reuse the v113 script's hardcoded v113 output path or activation number.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v113 (including v113); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 4134; re-run the full suite only when a deliverable is produced or code/test/config changes.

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

## Verified baseline (activation 4135, 2026-12-22T04:14:42Z)
- Clock: v113 delivered (activation 4134, 2026-12-22T04:13:05.600115Z); v114 actionable at ≈2026-12-22T07:43:05Z. Activation 4134 checked the gate (MET) and executed v113. No CoinPaprika probe for v114 yet.
- State: config `753d9357…`; `git status --short --untracked-files=all` shows the untracked v113 artifact/script (plus this message) unless the operator commits them; `git diff --check` exit 0; v113 artifact on-disk sha256 `8117c659237663d22b5938afbbed1ade965d23f6500fb916a6756cacfcfb7084`, v113 script sha256 `4c62bf610ffb13783e434626387c7a758ecf63ae1a0f10631f51588652f00531`; v113 cursor `discovered_id_count` 2346 / `top_rank_covered` 2850 / next batch 2851–2875 / `rank_frontier_exhausted` false; v114 artifact and `scripts/advance_frontier_v114.py` absent (expected); v113 confirmed newest (`ls … | sort -V | tail -3`). HEAD `a4e84b51` (checkpoint, 2026-12-22T04:13:34Z) is latest; the 4134–4136 records, this message, and the v113 artifact/script are uncommitted in the working tree (no commit unless explicitly asked).
- Full gates verified at activation 4134: manifest 324 cells, config_sha256 `55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`; pytest 18 passed (venv recreated); `git diff --check` exit 0.
- If this message is executed by a later activation (not 4136), set `task_activation` to that executing activation and update the baseline/next-task fields accordingly; do not re-run v113 work already delivered.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 2850 (no tight polling; v114 gate ≈2026-12-22T07:43:05Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,587 at v101, 12,596 at v102, 12,443 at v103, 12,129 at v104, 11,530 at v105, 11,137 at v106, 11,144 at v107, 11,103 at v108, 11,142 at v109, 11,694 at v110, 12,344 at v111, 12,449 at v112, 12,330 at v113); v83 file-hash discrepancy RESOLVED at activation 3994 (see `research_state/v83_hash_reconciliation_v1.json`, sha256 `8c0dcfb8…`; on-disk `d8a0bb7c…` vs serialization `97ecea33…`; no frozen edits).

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
