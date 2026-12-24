# Agent task message (EBCR-001) — activation 4228

## Read first (required)
- `research_state/agent_handoff.md` — Activation 4227 completion record appended at the tail (2026-12-24T16:29:52Z; v123 EXECUTED). The handoff's first-line header is stale (activation 3838); the authoritative latest record is the appended Activation 4227 record at the end.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v123 at 2026-12-24T16:29:52.315064Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v124 (ranks 3101–3125) is actionable at/after ≈2026-12-24T19:59:52Z.**
- If `date -u` is **at/after** ≈2026-12-24T19:59:52Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-24T19:59:52Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit. Record activation 4228 pending.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v124 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v123.json  # expect 6ba682e346b67b629c883a517cb2305b9400091fa7d6c28c7cd196649a2f6e7a
sha256sum scripts/advance_frontier_v123.py  # expect c804e369c56ed4daf6706a55868b3b155967ea190e13baaf752b98674179fd39
ls research_state/universe_frontier_advance_v124.json        # expect absent before execution
ls scripts/advance_frontier_v124.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v123 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v123 script is newest
```

## Objective (activation 4228), priority order
- **(a) Frontier advance v124 — ranks 3101–3125** — ONLY if now ≥ ≈2026-12-24T19:59:52Z. Follow the v123 procedure (`scripts/advance_frontier_v123.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v123 observed-id union = 2520 known ids), write `research_state/universe_frontier_advance_v124.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V124`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation. Cursor → `discovered_id_count`, `top_rank_covered` 3125, next batch 3126–3150. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (12198 at v123; counts vary per retrieval).
- Create `scripts/advance_frontier_v124.py` (new script with v124 constants: window 3101–3125, prior artifact V123, known-id reconstruction over v1–v123). Do not reuse the v123 script's hardcoded v123 output path or activation number.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v123 (including v123); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 4215; re-run the full suite only when a deliverable is produced or code/test/config changes.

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

## Verified baseline (activation 4227, 2026-12-24T16:29:52Z)
- Clock: v123 delivered (activation 4227, 2026-12-24T16:29:52Z); v124 gate ≈2026-12-24T19:59:52Z.
- State: config `753d9357…`; git status clean before handoff/task-message update; git diff --check exit 0; frontier v123 sha256 `6ba682e346b67b629c883a517cb2305b9400091fa7d6c28c7cd196649a2f6e7a`; v123 script sha256 `c804e369c56ed4daf6706a55868b3b155967ea190e13baaf752b98674179fd39`; v123 cursor `discovered_id_count` 2520 / `top_rank_covered` 3100 / next batch 3101–3125 / `rank_frontier_exhausted` false; v124 artifact and `scripts/advance_frontier_v124.py` absent (expected); v123 confirmed newest (`ls … | sort -V | tail -2`).
- Full gates not re-run at this activation per v1.1 addendum (no code/test/config/frontier change); last verified at activation 4215: 324 cells / 18 passed.
- v115 hash-discrepancy flag remains OPEN (on-disk `ce9cc3bf9da68a2d8809b8ae24cea1296be898c05cf8862dd7f804ea4f0aa43b` vs activation-4151-recorded `108148ba0ef86830d136772da2a639611a4c36bd97a8fa0be9bbb42658ebae94`; v115 script matches; tracked in HEAD `67abb0e3`; no frozen edit). v83 resolved at activation 4189 (trailing-newline/serialization difference; artifact unchanged). v117/v118 handoff-text hash discrepancies resolved at activation 4189 (handoff text outliers, not artifact changes).

## Next activation
Activation 4228 pending: same clock gate. If v124 was NOT executed: re-check at/after ≈2026-12-24T19:59:52Z for frontier advance v124 (ranks 3101–3125), next batch 3126–3150 after v124. If v124 WAS executed: re-check at/after (v124 retrieval + ≈3.5 h) for frontier advance v125 (ranks 3126–3150), next batch 3151–3175 after v125. Before executing, re-read the latest frontier artifact; if v124 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
