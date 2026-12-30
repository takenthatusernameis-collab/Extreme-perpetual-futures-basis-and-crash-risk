# Initial task message — activation 4431 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4430** completion record (2026-12-30T00:19:59Z): **NO-OP** (clock gate not met); v144 EXECUTED (ranks 3601–3625) at activation 4424; cursor `discovered_id_count` 2863 / `top_rank_covered` 3625 / next batch 3626–3650 / `rank_frontier_exhausted` false. v144 artifact and script are tracked in HEAD (last committed in `78cacfa3`) with a clean worktree. v145 not executed; v145 artifact/script absent. `next_hypothesis_sequence` 5.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` and `resumable-research-operations` before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v144 at 2026-12-30T00:01:52.069735Z**. Cooldown ≈3.5 h.
- **Frontier advance v145 (ranks 3626–3650) is actionable at/after ≈2026-12-30T03:31:52Z** (v144 retrieval + ≈3.5 h).
- If `date -u` is **at/after** ≈2026-12-30T03:31:52Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-30T03:31:52Z and no state change is detected: run the cheap check below, then **exit as NO-OP**.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v145 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean (v144 artifact/script tracked; only handoff/task-message updates if any)
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v144.json   # expect 2cdefb6a5f6a40ece865579b7b6e903a2acdd13c5b3c768ef1da1d7504ea643c (on-disk file hash)
sha256sum scripts/advance_frontier_v144.py            # expect 426b19f6179368b2475da333ae6afdaab61c209de6dabbb9580b74da5bfc2ad9
ls research_state/universe_frontier_advance_v145.json        # expect absent before execution
ls scripts/advance_frontier_v145.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v144 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v144 script is newest
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v144.json')); print(d['cursor'])"  # expect 2863 / 3625 / 3626-3650 / false
python3 -c "import json; d=json.load(open('research_state/hypothesis_registry.json')); print(d['next_hypothesis_sequence'])"  # expect 5
```

## Objective (activation 4431), priority order
- **(a) Frontier advance v145 — ranks 3626–3650** — ONLY if now ≥ ≈2026-12-30T03:31:52Z. Follow the v144 procedure (`scripts/advance_frontier_v144.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v144 known-id union = **2863** known ids. Window items 25 (ranks 3626–3650); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v145.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V145`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4431 if executed; do not copy earlier activations).
  - Create `scripts/advance_frontier_v145.py` with v145 constants: window 3626–3650, prior artifact V144, known-id reconstruction over v1–v144. Do not reuse the v144 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; no self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3650, next batch 3651–3675, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v144 (including v140–v144); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 324 cells / 18 passed at activation 4413 (v143 delivery) and again at activation 4424 (v144 delivery); re-run the full suite only when a deliverable is produced or code/test/config changes.

## Known open blockers carried forward
- v115 file-hash discrepancy remains OPEN (on-disk v115 artifact sha256 `ce9cc3bf9da68a2d8809b8ae24cea1296be898c05cf8862dd7f804ea4f0aa43b` vs activation-4151-recorded file hash `108148ba0ef86830d136772da2a639611a4c36bd97a8fa0be9bbb42658ebae94`; v115 script sha256 `adb74cd5363eb8d0e444cc5c0a34a1bb6a972e34d87171b841c480ab1abf1604` matches; tracked in HEAD, clean tree; no edit/rewrite). It was not re-executed in activation 4430.
- Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved.
- No free historical PIT exchange status series.
- EBCR-H002/H003: needs a new experiment ID, independent preregistered rationale, and a NEW anchor/config; EBCR-H004: status change requires a separate preregistration decision.
- Frontier discovery open-ended at rank 3625 (v144; no tight polling; v145 gate ≈2026-12-30T03:31:52Z; next batch 3651–3675 after v145).
- Source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (11,770 at v144, 11,668 at v142, etc.).
- v83 hash discrepancy was resolved at activation 3994 (trailing-newline/serialization difference; artifact unchanged).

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
EOF
echo done