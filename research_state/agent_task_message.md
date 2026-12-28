# Initial task message — activation 4376 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4375** completion record (2026-12-28T02:48:15Z), which recorded a NO-OP (clock gate not met); v138 (ranks 3451–3475) EXECUTED at activation 4365 (2026-12-28T02:29:02.226863Z); cursor `discovered_id_count` 2771 / `top_rank_covered` 3475 / next batch 3476–3500 / `rank_frontier_exhausted` false. See also this file (initial task message for the next activation, 4376).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` and `resumable-research-operations` before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v138 at 2026-12-28T02:29:02.226863Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v139 (ranks 3476–3500) is actionable at/after ≈2026-12-28T05:59:02Z** (v138 retrieval + ≈3.5 h).
- If `date -u` is **at/after** ≈2026-12-28T05:59:02Z: gate is met — proceed to objective (a).
- If `date -u` is **before** ≈2026-12-28T05:59:02Z and no state change is detected: run the cheap check below, then **exit as NO-OP**.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v139 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Current state at activation 4376 (2026-12-28T02:48:15Z)
- v138 EXECUTED at activation 4365 (2026-12-28T02:29:02.226863Z); v139 NOT executed. v138 cursor `discovered_id_count` 2771 / `top_rank_covered` 3475 / next batch 3476–3500 / `rank_frontier_exhausted` false.
- v138 artifact sha256 `f829ccd3f1d36c584f87aea690108d23bd246970321664d743a3c75af482e65e` (compact content sha256 `5f020240026dcd0ae417b8659c4f7706828632ae7536d6ba2ceb2bb2b53981e4`); v138 script sha256 `512a51a6682a2326a2d47286623efd6999fa7dcd0da0a3202ec20a9a12fa1f17`; v137 artifact sha256 `bc91bbaeed0e68f123c3f1aa172899e8c40315ac5e588372622b06fd07ed30ce`; v137 script sha256 `0ed3739b3588290555a6a35b47cc6bbc316446f4df2c707605bd54295db92a4b`.
- v138 source `response_sha256` `7e8c6f748c8875d408f3e75710695b5d5aaa7681fabd769a3f25b5f43a53be0f`; `total_items_in_response` 63151, `ranked_items_in_response` 11655; dedup against v1–v137 known-id union = 2763 known ids; window items 25; net new candidates 8; duplicates skipped 17; symbol collisions 0.
- Full gates verified at activation 4365: 324 cells / 18 passed; `git diff --check` exit 0; config sha256 unchanged `753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16`.
- Hypothesis registry: H001 `tested_not_supported`; H002/H003/H004 `registered_secondary_not_tested`; `next_hypothesis_sequence` 5. Registry sha256 `d5b299bf092b4ed60d0e67b7e55c856b5b4ba0b1569515dbec685a7c86adc154`.
- v139 artifact and `scripts/advance_frontier_v139.py` absent (expected before execution).

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v138.json   # expect f829ccd3f1d36c584f87aea690108d23bd246970321664d743a3c75af482e65e
sha256sum scripts/advance_frontier_v138.py          # expect 512a51a6682a2326a2d47286623efd6999fa7dcd0da0a3202ec20a9a12fa1f17
ls research_state/universe_frontier_advance_v139.json        # expect absent before execution
ls scripts/advance_frontier_v139.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v138 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v138 script is newest
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v138.json')); print(d['cursor'])"  # expect discovered_id_count 2771 / top_rank_covered 3475 / next batch 3476-3500 / false
python3 -c "import json; d=json.load(open('research_state/hypothesis_registry.json')); print(d['next_hypothesis_sequence'])"  # expect 5
```

## Objective (activation 4376), priority order
- **(a) Frontier advance v139 — ranks 3476–3500** — ONLY if now ≥ ≈2026-12-28T05:59:02Z. Follow the v138 procedure (`scripts/advance_frontier_v138.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v138 known-id union = **2771** known ids. Window items 25 (ranks 3476–3500); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v139.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V139`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4376 if executed; do not copy 4365/4367/4369/4370/4371/4372/4373/4374/4375).
  - Create `scripts/advance_frontier_v139.py` with v139 constants: window 3476–3500, prior artifact V138, known-id reconstruction over v1–v138. Do not reuse the v138 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; no self-referential hash fields.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3500, next batch 3501–3525, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v138 (including v138); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified at activation 4365: 324 cells / 18 passed; re-run the full suite only when a deliverable is produced or code/test/config changes.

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
.venv/bin/python -m pytest -q tests                                                # expect 18 passed
git diff --check
```
Recreate `.venv` if absent (`python3 -m venv .venv && .venv/bin/python -m pip install -q pytest`; it is gitignored).

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
