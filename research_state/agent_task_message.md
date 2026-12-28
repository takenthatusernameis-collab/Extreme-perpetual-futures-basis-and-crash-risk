# Initial task message — activation 4381 (EBCR-001)

## Read first (required)
- `research_state/agent_handoff.md` — latest record: Activation 4380 completion (2026-12-28T10:17:24Z): NO-OP (v140 clock gate not met). v139 (ranks 3476–3500) EXECUTED at activation 4376 (2026-12-28T10:11:12.239167Z); cursor `discovered_id_count` 2783 / `top_rank_covered` 3500 / next batch 3501–3525 / `rank_frontier_exhausted` false. v140 artifact and `scripts/advance_frontier_v140.py` are absent. See `research_state/agent_handoff.md` for activation 4381.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` and `resumable-research-operations` before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v139 at 2026-12-28T10:11:12.239167Z**. Cooldown ≈3.5 h.
- **Frontier advance v140 (ranks 3501–3525) is actionable at/after ≈2026-12-28T13:41:12Z**.
- If `date -u` is at/after that time: gate met — proceed to objective (a).
- If before: run the cheap check below, then exit NO-OP.
- Do not tight-poll. Do not wait for the gate inside an activation.
- Before executing, re-read the latest frontier artifact; if v140 or newer exists, do not duplicate — advance from the newest and update the next batch accordingly.

## Cheap check (run when the gate is not yet met)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all     # expect clean apart from handoff/task-message updates
git diff --check                             # expect exit 0
sha256sum research_state/universe_frontier_advance_v139.json   # expect d53027e40bbc1264727e8618c363c7e1e093ca9ed09af95a4099fcf017807d64
sha256sum scripts/advance_frontier_v139.py          # expect d5aa42d953b6b87c20a3d9551571d866b104b0c66259722c7ba1775cdf7fc556
ls research_state/universe_frontier_advance_v140.json        # expect absent before execution
ls scripts/advance_frontier_v140.py                          # expect absent before execution (create only on execution)
ls research_state/universe_frontier_advance_v*.json | sort -V | tail -2   # confirm v139 newest
ls scripts/advance_frontier_v*.py | sort -V | tail -2                    # confirm v139 script is newest
python3 -c "import json; d=json.load(open('research_state/universe_frontier_advance_v139.json')); print(d['cursor'])"  # expect 2783 / 3500 / 3501-3525 / false
python3 -c "import json; d=json.load(open('research_state/hypothesis_registry.json')); print(d['next_hypothesis_sequence'])"  # expect 5
```

## Objective (activation 4381), priority order
- **(a) Frontier advance v140 — ranks 3501–3525** — ONLY if now ≥ ≈2026-12-28T13:41:12Z. Follow the v139 procedure (`scripts/advance_frontier_v139.py`), with these corrections:
  - Fresh CoinPaprika `/v1/coins`; record retrieval UTC + `response_sha256`; re-check and record `ranked_items_in_response`.
  - Dedup against the reconstructed v1–v139 known-id union = **2783** known ids. Window items 25 (ranks 3501–3525); record new/duplicates/collisions.
  - Write `research_state/universe_frontier_advance_v140.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V140`, status `rank_unverified_discovery_only`, `task_activation` = 4381.
  - Create `scripts/advance_frontier_v140.py` with v140 constants: window 3501–3525, prior artifact V139, known-id reconstruction over v1–v139. Do not reuse the v139 script's hardcoded output path or activation number.
  - Hash fix: after writing, compute and record the **exact on-disk file sha256** (payload including the trailing newline) as well as the compact content sha256. Record the on-disk file hash externally in the handoff; no self-referential hash fields in the artifact.
  - Cursor → `discovered_id_count` (actual new count), `top_rank_covered` 3525, next batch 3526–3550, `rank_frontier_exhausted` false.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Do NOT re-run completed work
Frontier advances v1–v139 (including v139); candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit — unless an input changes. Test gate verified 324 cells / 18 passed at activation 4365; v130 delivery at 4296, v131 delivery at 4303, v136 delivery at 4348, v137 delivery at 4355, v138 delivery at 4365 and v139 delivery at 4376 each recorded 324 cells / 18 passed; re-run the full suite only when a deliverable is produced or code/test/config changes.

## Preserve invariants (must remain true and unchanged)
Exclusions n=336 (28 `basis_incomplete` + 308 `incomplete_forward_horizon`); integrated 5,010 rows / 5,346 basis observations; anchor co-primary adjusted p-values `crash_incidence_15pct` 0.24830545694889028 and `expected_shortfall_5pct_forward_mae` 0.9485; EBCR-H001 `tested_not_supported`; EBCR-H002/H003/H004 `registered_secondary_not_tested`; `next_hypothesis_sequence` 5. No frozen artifact edits, no preregistration from grid hits, no deletion or rewriting of null/contradictory/failed evidence.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
