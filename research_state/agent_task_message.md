# Agent task message (EBCR-001) — activation 4240

## Read first (required)
- `research_state/agent_handoff.md` — Activation 4239 completion record appended at the tail (2026-12-24T21:26:33Z; v125 NOT executed, NO-OP). The handoff's first-line header is activation 4236; the authoritative latest record is the appended Activation 4239 record at the end.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v124 at 2026-12-24T21:23:30.218544Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v125 (ranks 3126–3150) is actionable at/after ≈2026-12-25T00:53:30Z.**
- If `date -u` is **at/after** ≈2026-12-25T00:53:30Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-25T00:53:30Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit. Record activation 4240 pending.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v125 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v124.json  # expect 225491d72cdc22aa16bbe2deb7776d01b216e843d713d2331a59d7f352cb81c1
sha256sum scripts/advance_frontier_v124.py  # expect 61bfa94455e68742913a1fc8cd437d01e6e935dc5c1175e7c5c01b7b3b0fb188
ls research_state/universe_frontier_advance_v125.json        # expect absent before execution
ls scripts/advance_frontier_v125.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v124 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v124 script is newest
```

## Objective (activation 4240), priority order
- **(a) Frontier advance v125 — ranks 3126–3150** — ONLY if now ≥ ≈2026-12-25T00:53:30Z. Follow the v124 procedure (`scripts/advance_frontier_v124.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response` (12,156 at v124; counts vary per retrieval).
  - Dedup against the reconstructed v1–v124 known-id union = **2542** known ids. Window items 25 (ranks 3126–3150); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v125.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V125`, status `rank_unverified_discovery_only`, `task_activation` = the executing activation (4240 if executed; do not copy 4237/4238).
  - Create `scripts/advance_frontier_v125.py` with v125 constants: window 3126–3150, prior artifact V124, known-id reconstruction over v1–v124. Do not reuse the v124 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. For v125, record the on-disk file hash externally in the handoff; do not store self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count`, `top_rank_covered` 3150, next batch 3151–3175, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v124 (including v124); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified at activation 4237: 324 cells / 18 passed; re-run the full suite only when a deliverable is produced or code/test/config changes.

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

## Verified baseline (activation 4239, 2026-12-24T21:26:33Z)
- Clock: v124 delivered (activation 4237, 2026-12-24T21:23:30Z); v125 gate ≈2026-12-25T00:53:30Z.
- State: config `753d9357…`; git status clean before handoff/task-message update; git diff --check exit 0; frontier v124 on-disk sha256 `225491d7…`; v124 script sha256 `61bfa944…`; v124 cursor `discovered_id_count` 2542 / `top_rank_covered` 3125 / next batch 3126–3150 / `rank_frontier_exhausted` false; v125 artifact and `scripts/advance_frontier_v125.py` absent (expected); v124 confirmed newest.
- Full gates not re-run at this activation per v1.1 addendum (no code/test/config/frontier change); last verified at activation 4237: 324 cells / 18 passed.
- v123 `task_activation` metadata flag OPEN (artifact/script 4226 vs execution 4227; not edited).
- v115 on-disk sha256 `ce9cc3bf9da68a2d8809b8ae24cea1296be898c05cf8862dd7f804ea4f0aa43b` remains OPEN against the activation-4151-recorded `108148ba0ef86830d136772da2a639611a4c36bd97a8fa0be9bbb42658ebae94` (serialization-only, artifact not edited). v115 script sha256 `adb74cd5363eb8d0e444cc5c0a34a1bb6a972e34d87171b841c480ab1abf1604` matches.
- Do not commit unless explicitly asked.

## Next activation
Activation 4241 pending: same clock gate. If v125 was NOT executed: re-check at/after ≈2026-12-25T00:53:30Z for frontier advance v125 (ranks 3126–3150), next batch 3151–3175 after v125. If v125 WAS executed: re-check at/after (v125 retrieval + ≈3.5 h) for frontier advance v126 (ranks 3151–3175), next batch 3176–3200 after v126. Before executing, re-read the latest frontier artifact; if v125 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
EOF
echo written