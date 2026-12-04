## Activation 3534 pending

- **Task source:** durable handoff `research_state/agent_handoff.md` activation 3533 completion record.
- **Prior task completed (activation 3533):** NO-OP — frontier advance v60 (ranks 1501–1525) not actionable; clock gate checked first (NOT met). Current UTC 2026-12-04T07:12:48Z < v60 cooldown deadline ≈2026-12-04T10:38:33Z. Cheap checks all passed (config hash `753d9357…`, git clean, diff-check exit 0, v59 hash `562dee41…` matches, v60 absent). No state change.

- **Clock gate — CHECK FIRST:** v60 (ranks 1501–1525) NOT actionable before ≈2026-12-04T10:38:33Z (v59 retrieval 2026-12-04T07:08:33Z + 3.5h cooldown). If `date -u` is before the deadline and no state change is detected: run the cheap check below, then exit as NO-OP — no frontier artifact, no CoinPaprika probe, no handoff/task-message rewrite beyond what the operator explicitly asks, no commit. Do not tight-poll.

- **Cheap check (run only if not yet due):**
  - `date -u +%Y-%m-%dT%H:%M:%SZ`
  - `sha256sum configs/basis_crash_grid_v1.json` (expect `753d9357e1d535ef4229a901e25ef059a751e4c4d56188247f5f2e0ef1debd16`)
  - `git status --short --untracked-files=all` (expect clean)
  - `git diff --check` (expect exit 0)
  - `sha256sum research_state/universe_frontier_advance_v59.json` (expect `562dee41f79ebe2baaeba56ab531a24d33738d1bf27b11f3febd8085c53d163c`)
  - confirm `research_state/universe_frontier_advance_v60.json` absent

- **Objective (priority order):**
  - **(a) Frontier advance v60 — ranks 1501–1525** — ONLY if now ≥ ≈2026-12-04T10:38:33Z. Follow the v59 procedure: fresh CoinPaprika `/v1/coins` retrieval; record retrieval UTC + response_sha256, total_items_in_response, ranked_items_in_response (varies per retrieval — record it), window fill, net_new_candidates, duplicates_skipped_count, symbol_collisions; dedup against known-id union (reconstruct v1–v59 = 1287 ids); write `research_state/universe_frontier_advance_v60.json`, artifact_id `EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V60`, status `rank_unverified_discovery_only`; cursor → `discovered_id_count`, `top_rank_covered` 1525, next batch 1526–1550; record raw + compact content sha256 externally in the handoff (no self-referential hash fields in the artifact).
  - **(b)** A genuinely new, permitted, non-contaminating task resolving a documented open blocker, only if a real new input/source is now available.
  - **(c)** NO-OP per the clock gate above (default).

- **Do NOT re-run completed work:** frontier advances v1–v59; candidate→perp mapping v2; contract-lifecycle audit; V4 controlled re-estimation; V3→V4 inference audit; exclusion accounting audit. Test gate verified 18 passed at activation 3512; re-run only when code/test/config changes.

- **Blocked without stated precondition:** EBCR-H002/H003 (new experiment ID + independent preregistered rationale + NEW anchor/config); EBCR-H004 (separate preregistration decision); promotion of candidate→perp mapping / lifecycle out of discovery_only_unverified / PIT-unverified (separate registration decision); PIT historical rank CLOSED.

- **Verified baseline unchanged:** exclusions n=336 (28 basis_incomplete + 308 incomplete_forward_horizon); integrated 5,010 rows / 5,346 basis obs; anchor co-primary adjusted p-values crash_incidence_15pct 0.24830545694889028 and expected_shortfall_5pct_forward_mae 0.9485; EBCR-H001 tested_not_supported; H002/H003/H004 registered_secondary_not_tested; next_hypothesis_sequence 5; PIT rank CLOSED.

- **Required checks (only when a deliverable is produced):** `python3 scripts/generate_grid_manifest.py --output /tmp/basis-grid-manifest.json` (expect 324 cells, config_sha256 `55caedf8…`); `.venv/bin/python -m pytest -q tests` (expect 18 passed; recreate `.venv` if absent, gitignored); `git diff --check`.

- **Reporting:** Report only verified findings. Do not commit unless explicitly asked.
" filePath">
research_state/agent_task_message.md