# Agent task message (EBCR-001) — activation 3561

## Read first (required)
- `research_state/agent_handoff.md` — activation 3560 (NO-OP; clock gate not met) → activation 3561.
- `prompts/continuous_research_operating_contract_v1.md`, `prompts/continuous_research_operating_contract_v1_1_addendum.md`, `docs/research_protocol.md`.
- `configs/basis_crash_grid_v1.json` (frozen) and `docs/sources.md`; load `.agents/skills/point-in-time-universe/SKILL.md` (and `resumable-research-operations`) before frontier work.

## Clock gate — CHECK FIRST, THEN STOP IF NOT MET
- Last frontier retrieval/creation: **v62 at 2026-12-05T03:53:54Z**. Cooldown convention ≈**3.5 h**.
- **Frontier advance v63 (ranks 1576–1600) is NOT actionable before ≈2026-12-05T07:23:54Z.**
- If `date -u` is **before** 2026-12-05T07:23:54Z and no state change is detected: run the cheap check below, then **exit as NO-OP**.
- Do not tight-poll.

## Cheap check (only something to run if not yet due)
```bash
date -u +%Y-%m-%dT%H:%M:%SZ
sha256sum configs/basis_crash_grid_v1.json   # expect 753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16
git status --short --untracked-files=all
git diff --check
sha256sum research_state/universe_frontier_advance_v62.json   # expect f5158fbe2dc9d0e242f0b70827c02b3314bef5317bb14216caa4ef103991aa2d
```

## Objective (activation 3561), priority order
- **(a) Frontier advance v63 — ranks 1576–1600** — ONLY if now ≥ ≈2026-12-05T07:23:54Z. Follow the v62 procedure.
- **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
- **(c)** NO-OP per the clock gate above.

## Preserve invariants (must remain true and unchanged)
Exclusions n=336 (28 `basis_incomplete` + 308 `incomplete_forward_horizon`); integrated 5,010 rows / 5,346 basis observations; anchor co-primary adjusted p-values `crash_incidence_15pct` 0.24830545694889028 and `expected_shortfall_5pct_forward_mae` 0.9485; EBCR-H001 `tested_not_supported`; EBCR-H002/H003/H004 `registered_secondary_not_tested`; `next_hypothesis_sequence` 5.

## Reporting
Report only verified findings. Do not commit unless explicitly asked.
