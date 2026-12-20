# Agent task message (EBCR-001) — activation 4051

## Read first (required)
- `research_state/agent_handoff.md` — activation 4050 completion record appended (2026-12-20T00:07:23Z, v105 NOT executed — clock gate NOT met; v104 remains the newest frontier artifact/script). Activation 4050 and prior task texts are superseded by this message.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v104 at 2026-12-20T00:05:35.378368Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v105 (ranks 2626–2650) is actionable at/after ≈2026-12-20T03:35:35Z.**
- If `date -u` is **at/after** ≈2026-12-20T03:35:35Z: gate is met — proceed to objective (a) below.
- If `date -u` is **before** ≈2026-12-20T03:35:35Z and no state change is detected: run the cheap check below, then **exit as NO-OP** — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v105 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean (v104 artifact/script committed in HEAD d405dff3)
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v104.json  # expect 3eaf06849d31ccee0cff60d5769792cd906e0d1828a00ad2372821e211cee77d
sha256sum scripts/advance_frontier_v104.py                  # expect dce301cae56009c2ec1d42d55f8627a2a4e501dc0ba29994c2c89334f4b614d9
ls research_state/universe_frontier_advance_v105.json        # expect absent before execution
ls scripts/advance_frontier_v105.py                          # expect absent before execution (create only on execution)
```

## Objective (activation 4051), priority order
- **(a) Frontier advance v105 — ranks 2626–2650** — ONLY if now ≥ ≈2026-12-20T03:35:35Z. Follow the v104 procedure (`scripts/advance_frontier_v104.py`): fresh CoinPaprika `/v1/coins`, record retrieval UTC + response_sha256, dedup against the known-id union (reconstructed v1–v104 observed-id union = 2177 known ids), write `research_state/universe_frontier_advance_v105.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V105`, status `rank_unverified_discovery_only`, `task_activation` set to the executing activation (not hard-coded to 4051 if a later activation executes). Cursor → `discovered_id_count`, `top_rank_covered` 2650, next batch 2651–2675. Record both hashes externally in the handoff; do not store self-referential hash fields. Re-check and record the `ranked_items_in_response` count each retrieval (12,129 at v104; counts vary per retrieval).
- Create `scripts/advance_frontier_v105.py` (new script with v105 constants: window 2626–2650, prior artifact V104, known-id reconstruction over v1–v104). Do not reuse the v104 script's hardcoded v104 output path or activation number.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available. The v83 file-hash discrepancy is already resolved (activation 3994, `research_state/v83_hash_reconciliation_v1.json`); do not re-litigate it unless new evidence appears.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v104 (including v104); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 18 passed at activation 4049/4050; re-run the full suite only when a deliverable is produced or code/test/config changes.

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

## Verified baseline (activation 4050, 2026-12-20T00:07:23Z)
- Clock: v104 delivered (activation 4049); v105 actionable at ≈2026-12-20T03:35:35Z. Gate NOT met at 2026-12-20T00:07:23Z (~3 h 28 m remaining). No CoinPaprika probe for v105; no v105 artifact/script.
- State: config `753d9357…`; `git status --short --untracked-files=all` clean (v104 artifact/script tracked in HEAD d405dff3, commit 2026-12-20T00:06:29Z); `git diff --check` exit 0; v104 file sha256 `3eaf06849d31ccee0cff60d5769792cd906e0d1828a00ad2372821e211cee77d`, v104 script sha256 `dce301cae56009c2ec1d42d55f8627a2a4e501dc0ba29994c2c89334f4b614d9`; v104 cursor `discovered_id_count` 2177 / `top_rank_covered` 2625 / next batch 2626–2650 / `rank_frontier_exhausted` false (re-read from artifact); v105 artifact and `scripts/advance_frontier_v105.py` absent (expected). v103 file sha256 `52a21dbabe8498c8d4a3db6e0758eb5330be4fcccbe6f8be44eee7bd78c7401e` and v103 script sha256 `2211d6c0c773bbf66a4277e6b08487b521a4a5a48ab982ea85f32e65404840a3` unchanged.
- Full gates at activation 4050 (no deliverable other than handoff/task-message update): manifest 324 cells / config_sha256 `55caedf84ac723289f70f49bbed4712c8195425feb4a95e737f3e8929479a0e0`; pytest 18 passed; `git diff --check` exit 0; `py_compile` of v104 script ok. No frozen edit, no frontier artifact prior to v104, no commit.
- Note: a superseded 4049 placeholder record (2026-12-19T22:05:18Z) in the handoff states v104 was absent; the authoritative 4049 record is 2026-12-20T00:06:01Z, and v104 is committed in HEAD d405dff3.

## Known open blockers
Raw ingestion snapshots absent (`data/raw/` gitignored) → re-ingestion not reproducible (derived data only); data revision behavior unresolved; no free historical PIT exchange status series; EBCR-H002/H003/H004 gated as above; frontier discovery open-ended at rank 2625 (no tight polling; v105 gate ≈2026-12-20T03:35:35Z); source `ranked_items_in_response` count varies between retrievals and must be recorded per retrieval (12,587 at v101, 12,596 at v102, 12,443 at v103, 12,129 at v104); v83 file-hash discrepancy RESOLVED at activation 3994 (see `research_state/v83_hash_reconciliation_v1.json`, sha256 `8c0dcfb8…`; on-disk `d8a0bb7c…` vs serialization `97ecea33…`; no frozen edits).

## Reporting
Report only verified findings. Do not commit unless explicitly asked.