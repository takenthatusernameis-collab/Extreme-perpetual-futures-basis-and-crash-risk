#!/usr/bin/env python3
"""Frontier advance v124: ranks 3101-3125 from CoinPaprika /v1/coins.

Follows the v123 procedure: fresh retrieval, response_sha256, dedup against
the reconstructed v1-v123 known-id union (2520 known ids), write
research_state/universe_frontier_advance_v124.json with artifact_id
EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V124, status
rank_unverified_discovery_only on each candidate. Cursor advances:
discovered_id_count, top_rank_covered 3125, next batch 3126-3150.
Hashes recorded externally in the handoff; no self-referential hash fields.
On-disk file sha256 (including trailing newline) is computed and printed.
"""
import json
import hashlib
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FRONTIER_DIR = ROOT / "research_state"
OUT_PATH = FRONTIER_DIR / "universe_frontier_advance_v124.json"
SOURCE_URL = "https://api.coinpaprika.com/v1/coins"
ARTIFACT_ID = "EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V124"
SCHEMA_VERSION = "1.0"
PROGRAM_ID = "EBCR-001"
TASK_ACTIVATION = 4237
RANK_WINDOW_START = 3101
RANK_WINDOW_END = 3125
PRIOR_ARTIFACT_ID = "EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V123"


def fetch_coinpaprika():
    req = urllib.request.Request(SOURCE_URL, headers={"User-Agent": "ebcr-research/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        raw = resp.read()
    retrieved_at = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    if "." not in retrieved_at:
        retrieved_at = retrieved_at.replace("Z", ".000000Z")
    response_sha256 = hashlib.sha256(raw).hexdigest()
    data = json.loads(raw.decode("utf-8"))
    return raw, retrieved_at, response_sha256, data


def reconstruct_known_ids():
    known = set()
    seed = FRONTIER_DIR / "universe_frontier.json"
    if seed.exists():
        with open(seed) as f:
            seed_art = json.load(f)
        for c in seed_art.get("candidates_discovered", []):
            known.add(c["id"])
    for v in range(1, 124):
        p = FRONTIER_DIR / f"universe_frontier_advance_v{v}.json"
        if not p.exists():
            raise FileNotFoundError(f"missing frontier artifact {p}")
        with open(p) as f:
            art = json.load(f)
        for c in art.get("candidates_discovered_delta", []):
            known.add(c["id"])
    return known


def main():
    raw, retrieved_at, response_sha256, data = fetch_coinpaprika()
    total_items = len(data)
    ranked = [c for c in data if isinstance(c.get("rank"), int) and c["rank"] >= 1]
    ranked.sort(key=lambda c: c["rank"])
    ranked_items_in_response = len(ranked)

    known_ids = reconstruct_known_ids()

    window = [c for c in ranked if RANK_WINDOW_START <= c["rank"] <= RANK_WINDOW_END]
    window.sort(key=lambda c: c["rank"])

    new_candidates = []
    duplicates = []
    seen_symbols = {}
    symbol_collisions = []

    for c in window:
        cid = c["id"]
        sym = c.get("symbol")
        if cid in known_ids:
            duplicates.append({"id": cid, "rank": c["rank"], "reason": "already in known-id union"})
            continue
        if sym and sym in seen_symbols and seen_symbols[sym] != cid:
            symbol_collisions.append({
                "symbol": sym,
                "new_candidate_id": cid,
                "new_candidate_rank": c["rank"],
                "existing_candidate_ids": [seen_symbols[sym]],
            })
        seen_symbols[sym] = cid
        new_candidates.append({
            "id": cid,
            "rank": c["rank"],
            "name": c.get("name"),
            "symbol": sym,
            "status": "rank_unverified_discovery_only",
        })

    cursor = {
        "discovered_id_count": len(known_ids) + len(new_candidates),
        "top_rank_covered": RANK_WINDOW_END,
        "next_batch_start_rank": RANK_WINDOW_END + 1,
        "next_batch_end_rank": RANK_WINDOW_END + 25,
        "rank_frontier_exhausted": False,
    }

    artifact = {
        "artifact_id": ARTIFACT_ID,
        "schema_version": SCHEMA_VERSION,
        "program_id": PROGRAM_ID,
        "created_at_utc": retrieved_at,
        "task_activation": TASK_ACTIVATION,
        "purpose": "universe_frontier_advance",
        "prior_artifact": PRIOR_ARTIFACT_ID,
        "source": {
            "endpoint": SOURCE_URL,
            "retrieved_at_utc": retrieved_at,
            "response_sha256": response_sha256,
            "total_items_in_response": total_items,
            "ranked_items_in_response": ranked_items_in_response,
        },
        "frontier_state": {
            "rank_window_scanned": [RANK_WINDOW_START, RANK_WINDOW_END],
            "known_ids_before_dedup": len(known_ids),
            "items_in_rank_window": len(window),
            "net_new_candidates": len(new_candidates),
            "duplicates_skipped_count": len(duplicates),
            "symbol_collisions_count": len(symbol_collisions),
        },
        "discovery_method": "coinpaprika_rank_descending",
        "candidates_discovered_delta": new_candidates,
        "duplicates_skipped": duplicates,
        "symbol_collisions": symbol_collisions,
        "cursor": cursor,
    }

    compact = json.dumps(artifact, sort_keys=True, separators=(",", ":")).encode("utf-8")
    compact_sha256 = hashlib.sha256(compact).hexdigest()

    with open(OUT_PATH, "w") as f:
        json.dump(artifact, f, indent=2)
        f.write("\n")

    # On-disk file sha256 (including trailing newline)
    on_disk_bytes = OUT_PATH.read_bytes()
    on_disk_sha256 = hashlib.sha256(on_disk_bytes).hexdigest()

    script_source = Path(__file__).read_bytes()
    script_sha256 = hashlib.sha256(script_source).hexdigest()

    print(f"retrieved_at_utc: {retrieved_at}")
    print(f"response_sha256: {response_sha256}")
    print(f"total_items_in_response: {total_items}")
    print(f"ranked_items_in_response: {ranked_items_in_response}")
    print(f"known_ids_before_dedup: {len(known_ids)}")
    print(f"items_in_rank_window: {len(window)}")
    print(f"net_new_candidates: {len(new_candidates)}")
    print(f"duplicates_skipped_count: {len(duplicates)}")
    print(f"symbol_collisions_count: {len(symbol_collisions)}")
    print(f"cursor discovered_id_count: {cursor['discovered_id_count']}")
    print(f"on_disk_file_sha256: {on_disk_sha256}")
    print(f"compact content sha256: {compact_sha256}")
    print(f"script sha256: {script_sha256}")
    print(f"wrote {OUT_PATH}")
    return {
        "retrieved_at": retrieved_at,
        "response_sha256": response_sha256,
        "total_items": total_items,
        "ranked_items": ranked_items_in_response,
        "known_ids": len(known_ids),
        "net_new": len(new_candidates),
        "duplicates": len(duplicates),
        "symbol_collisions": len(symbol_collisions),
        "discovered_id_count": cursor["discovered_id_count"],
        "on_disk_sha256": on_disk_sha256,
        "compact_sha256": compact_sha256,
        "script_sha256": script_sha256,
    }


if __name__ == "__main__":
    main()
