# Initial task message — activation 4470 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — authoritative latest record is the appended **Activation 4469** completion record (2026-12-31T01:36:40Z): **NO-OP** (clock gate not met). v148 EXECUTED (ranks 3701–3725) at activation 4463 (2026-12-31T01:12:26.358288Z); cursor `discovered_id_count` 2917 / `top_rank_covered` 3725 / next batch 3726–3750 / `rank_frontier_exhausted` false. v148 artifact on-disk sha256 `df44e33878774ae0bbf3852bae77ca7ce9dc389753f00b49f75f834baed470e7`; script sha256 `0458a2d01c80182b288d44d5b710d6e42c7666d9a39947dbae50d1936fb620c9`. v149 artifact/script absent. See this file for Activation 4469 and `research_state/agent_task_message.md` (initial task message for the next activation, 4470).
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v148 at 2026-12-31T01:12:26.358288Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v149 (ranks 3726–3750) is actionable at/after ≈2026-12-31T04:42:26Z** (v148 retrieval + ≈3.5 h).
- If `date -u` is **at/after** ≈2026-12-31T04:42:26Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-31T04:42:26Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no durable_state_upkeep artifact, no manifest regeneration, no pytest rerun, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v149 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v148.json   # expect df44e33878774ae0bbf3852bae77ca7ce9dc389753f00b49f75f834baed470e7
sha256sum scripts/advance_frontier_v148.py            # expect 0458a2d01c80182b288d44d5b710d6e42c7666d9a39947dbae50d1936fb620c9
ls research_state/universe_frontier_advance_v149.json        # expect absent before execution
ls scripts/advance_frontier_v149.py                          # expect absent before execution (create only on execution)
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v148.json')); print(d['cursor'])"  # expect 2917 / 3725 / 3726-3750 / false
python3 -c "import json; d=json.load(open('research_state/hypothesis_registry.json')); print(d['next_hypothesis_sequence'])"  # expect 5
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v148 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v148 script is newest
```

## Objective (activation 4470 / next 4471), priority order
- **(a) Frontier advance v149 — ranks 3726–3750** — ONLY if now ≥ ≈2026-12-31T04:42:26Z. Follow the v148 procedure (`scripts/advance_frontier_v148.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v148 known-id union = **2917** known ids. Window items 25 (ranks 3726–3750); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v149.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V149`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4470 if executed; do not copy earlier activations).
  - Create `scripts/advance_frontier_v149.py` with v149 constants: window 3726–3750, prior artifact V148, known-id reconstruction over v1–v148. Do not reuse the v148 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; no self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3750, next batch 3751–3775, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above. Activation 4463's gate was met (v148 executed at 2026-12-31T01:12:26.358288Z); Activations 4464–4469 gates were NOT met; this record (4469) is NO-OP. Activation 4470 re-checks the v149 gate.

## Do NOT re-run completed work
Frontier advances v1–v148 (including v140–v148); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 324 cells / 18 passed at activation 4463 (v148 delivery); re-run the full suite only when a deliverable is produced or code/test/config changes.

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

## Verified baseline (historical; activation 4355, 2026-12-27T22:54:35Z)
- Clock: v137 delivered (activation 4355, 2026-12-27T22:54:35.514769Z); v138 gate ≈2026-12-28T02:24:35Z.
- State: config `753d9357…`; git status clean before this completion record apart from new untracked v137 artifact/script; git diff --check exit 0; frontier v137 artifact on-disk sha256 `bc91bbaeed0e68f123c3f1aa172899e8c40315ac5e588372622b06fd07ed30ce` (compact content sha256 `a0dd2360bd4f656aa189b80b39d928add634be0d4007ce85061ea7b3d332834b`); v137 script sha256 `0ed3739b3588290555a3d7a4898b53355c9c193bd339128469f1b1a736dc5011`; v136 hashes unchanged (`3d43b1c1…` / `c76bae7d…`); v137 cursor `discovered_id_count` 2763 / `top_rank_covered` 3450 / next batch 3451–3475 / `rank_frontier_exhausted` false; v137 confirmed newest (`ls … | sort -V | tail -2` → v136/v137). Source retrieval: fresh CoinPaprika `/v1/coins` at 2026-12-27T22:54:35.514769Z, `response_sha256` `c14b5d8b8fdb339e58dad35f3e4d178714b0fb788b2e0a8de7c752ccced7097d`; `total_items_in_response` 63151, `ranked_items_in_response` 11520; dedup against v1–v136 known-id union = 2745 known ids; window items 25; net new candidates 18; duplicates skipped 7; symbol collisions 0.
- Required checks: `python3 scripts/generate_grid_manifest.py --output /tmp/basis-grid-manifest.json` → 324 cells, config_sha256 `55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`; `.venv/bin/python -m pytest -q tests` → 18 passed; `git diff --check` exit 0. Config sha256 unchanged `753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16`.
- State: new v137 artifact/script untracked pending operator commit instruction; no frozen edit, no commit made. Do not commit unless explicitly asked.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 3725 (v148); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,245 at v148); v115 file-hash discrepancy remains OPEN (on-disk v115 artifact sha256 `ce9cc3bf9da68a2d8809b8ae24cea1296be898c05cf8862dd7f804ea4f0aa43b` vs activation-4151-recorded file hash `108148ba0ef86830d136772da2a639611a4c36bd97a8fa0be9bbb42658ebae94`; v115 script sha256 `adb74cd5363eb8d0e444cc5c0a34a1bb6a972e34d87171b841c480ab1abf1604` matches; tracked, clean tree; no edit/rewrite); v83 file-hash discrepancy was resolved at activation 3994 (trailing-newline/serialization difference; artifact unchanged).

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
