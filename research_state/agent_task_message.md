# Agent task message (EBCR-001) — activation 4230

## Read first (required)
- `research_state/agent_handoff.md` — Activation 4229 completion record appended at the tail (2026-12-24T16:37:29Z; v124 NOT executed, clock gate not met; v123 hash discrepancy reconciled as trailing-newline serialization; v123 task_activation metadata discrepancy OPEN). The handoff's first-line header is stale (activation 3838); the authoritative latest record is the appended Activation 4229 record at the end.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v123 at 2026-12-24T16:29:52.315064Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v124 (ranks 3101–3125) is actionable at/after ≈2026-12-24T19:59:52Z.**
- If `date -u` is **at/after** ≈2026-12-24T19:59:52Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-24T19:59:52Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit. Record activation 4230 pending.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v124 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v123.json  # expect 5820af703824425811ab9a4dc9bbbbdbb3c1ab14551d88fb301d267193b9c702
sha256sum scripts/advance_frontier_v123.py  # expect c804e369c56ed4daf6706a55868b3b155967ea190e13baaf752b98674179fd39
ls research_state/universe_frontier_advance_v124.json        # expect absent before execution
ls scripts/advance_frontier_v124.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v123 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v123 script is newest
python3 - <<'PY'
import hashlib, json
b = open('research_state/universe_frontier_advance_v123.json', 'rb').read()
o = json.loads(b)
print('file', hashlib.sha256(b).hexdigest())
print('payload_no_trailing_NL', hashlib.sha256(json.dumps(o, indent=2).encode()).hexdigest())
print('compact_sorted', hashlib.sha256(json.dumps(o, sort_keys=True, separators=(',',':')).encode()).hexdigest())
print('task_activation', o['task_activation'], 'created_at', o['created_at_utc'])
PY
```
Expected reconciliation: file = payload + one `\n`; payload hash `6ba682e346b67b629c883a517cb2305b9400091fa7d6c28c7cd196649a2f6e7a` is the 4227-recorded value (the script printed the payload hash before writing the trailing newline); compact sorted `65ee1844f90b676d8a72a94f9e70595f6d27ecb4e00f491a6752a3539d0ad238` matches 4227. Do not edit the artifact. The v123 artifact records `task_activation` 4226 although `created_at_utc` is 2026-12-24T16:29:52Z (activation 4227); the v123 script constant is stale (4226). This is a metadata-only OPEN flag — do not "fix" the frozen artifact; the v124 script must set the actual executing activation (4230 if executed) and must not copy 4226.

## Objective (activation 4230), priority order
- **(a) Frontier advance v124 — ranks 3101–3125** — ONLY if now ≥ ≈2026-12-24T19:59:52Z. Follow the v123 procedure (`scripts/advance_frontier_v123.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response` (12,198 at v123; counts vary per retrieval).
  - Dedup against the reconstructed v1–v123 known-id union = **2520** known ids. Window items 25 (ranks 3101–3125); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v124.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V124`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4230 if executed; do not copy 4226).
  - Create `scripts/advance_frontier_v124.py` with v124 constants: window 3101–3125, prior artifact V123, known-id reconstruction over v1–v123. Do not reuse the v123 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. The v123 script printed a payload-only hash that excluded the trailing newline, which caused the 4227/4228 discrepancy. For v124, record the on-disk file hash externally in the handoff; do not store self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count`, `top_rank_covered` 3125, next batch 3126–3150, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available. (The v123 task_activation metadata flag is metadata-only and does not warrant re-execution or artifact editing; do not resolve it by re-running v123.)
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v123 (including v123); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified at activation 4229: 324 cells / 18 passed; re-run the full suite only when a deliverable is produced or code/test/config changes.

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

## Verified baseline (activation 4229, 2026-12-24T16:37:29Z)
- Clock: v123 delivered (activation 4227, 2026-12-24T16:29:52Z); v124 gate ≈2026-12-24T19:59:52Z.
- State: config `753d9357…`; git status clean before handoff/task-message update; git diff --check exit 0; frontier v123 on-disk sha256 `5820af70…` (reconciled: payload-only hash `6ba682e3…` excludes the trailing newline; compact content `65ee1844…` matches 4227); v123 script sha256 `c804e369…`; v123 cursor `discovered_id_count` 2520 / `top_rank_covered` 3100 / next batch 3101–3125 / `rank_frontier_exhausted` false; v124 artifact and `scripts/advance_frontier_v124.py` absent (expected); v123 confirmed newest. v123 `task_activation` metadata flag OPEN (artifact/script 4226 vs execution 4227; not edited).
- Full gates re-run at 4229 due to the documented integrity concern: 324 cells / config_sha256 `55caedf8…`; 18 passed; `git diff --check` exit 0.
- No frozen edit, no frontier artifact, no commit. Do not commit unless explicitly asked.

## Next activation
Activation 4230 pending: same clock gate. If v124 was NOT executed: re-check at/after ≈2026-12-24T19:59:52Z for frontier advance v124 (ranks 3101–3125), next batch 3126–3150 after v124. If v124 WAS executed: re-check at/after (v124 retrieval + ≈3.5 h) for frontier advance v125 (ranks 3126–3150), next batch 3151–3175 after v125. Before executing, re-read the latest frontier artifact; if v124 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.