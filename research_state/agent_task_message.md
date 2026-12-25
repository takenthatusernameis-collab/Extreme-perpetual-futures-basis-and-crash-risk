# Agent task message (EBCR-001) — activation 4271

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4270** completion record (2026-12-25T08:14:01Z, NO-OP); the file's first-line header is activation 4236. Do not rely on the header line alone.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` and `resumable-research-operations` before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v126 at 2026-12-25T07:58:53.607517Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v127 (ranks 3176–3200) is actionable at/after ≈2026-12-25T11:28:54Z.**
- If `date -u` is **at/after** ≈2026-12-25T11:28:54Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-25T11:28:54Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit. Record activation 4271 pending.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v127 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Current state at activation 4270 (2026-12-25T08:14:01Z)
- v127 NOT executed; gate NOT met (~3 h 15 m remaining). No CoinPaprika probe for v127.
- Cheap checks verified at 4270: config sha256 `753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16` matches; `git status` clean before handoff/task-message update; `git diff --check` exit 0; v126 file sha256 `427e73fd9d033a95ba81ce0d24640d0768d9f6fa7cc9233a87146d7472327a96`; v126 script sha256 `6ee8efb1b2f557106d5dbee0c5c74f7fe41fc2d33fe37b31c69ee4da6235f70c`; v127 artifact/script absent (expected); v126 confirmed newest (v125/v126).
- v126 cursor `discovered_id_count` 2584 / `top_rank_covered` 3175 / next batch 3176–3200 / `rank_frontier_exhausted` false. No frozen edit, no frontier artifact, no commit.
- Last full gate: activation 4261 — 324 cells / 18 passed. State unchanged since.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v126.json  # expect 427e73fd9d033a95ba81ce0d24640d0768d9f6fa7cc9233a87146d7472327a96
sha256sum scripts/advance_frontier_v126.py  # expect 6ee8efb1b2f557106d5dbee0c5c74f7fe41fc2d33fe37b31c69ee4da6235f70c
ls research_state/universe_frontier_advance_v127.json        # expect absent before execution
ls scripts/advance_frontier_v127.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v126 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v126 script is newest
```

## Objective (activation 4271), priority order
- **(a) Frontier advance v127 — ranks 3176–3200** — ONLY if now ≥ ≈2026-12-25T11:28:54Z. Follow the v126 procedure (`scripts/advance_frontier_v126.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response` (12,029 at v126; counts vary per retrieval).
  - Dedup against the reconstructed v1–v126 known-id union = **2584** known ids. Window items 25 (ranks 3176–3200); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v127.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V127`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4271 if executed; do not copy 4270).
  - Create `scripts/advance_frontier_v127.py` with v127 constants: window 3176–3200, prior artifact V126, known-id reconstruction over v1–v126. Do not reuse the v126 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. For v127, record the on-disk file hash externally in the handoff; do not store self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count`, `top_rank_covered` 3200, next batch 3201–3225, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v126 (including v126); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified at activation 4261: 324 cells / 18 passed; re-run the full suite only when a deliverable is produced or code/test/config changes.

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