#!/usr/bin/env python3
"""
Frontier advance v71 (ranks 1776–1800) — CoinPaprika /v1/coins retrieval.
Generated 2026-12-08T07:58:16Z.
"""
import json
import hashlib
from datetime import datetime, timezone

# Load the raw response saved at retrieval time
with open('/tmp/coinpaprika_v71_response.json') as f:
    raw_response = f.read()

response_sha256 = hashlib.sha256(raw_response.encode()).hexdigest()
data = json.loads(raw_response)

# Retrieval metadata
retrieval_utc = datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')
total_items = len(data)
ranked_items = sum(1 for c in data if c.get('rank', 0) >= 1)

# Window 1776–1800
window = [c for c in data if 1776 <= c.get('rank', 0) <= 1800]
window.sort(key=lambda c: c['rank'])

# Reconstruct known-id union from v1–v70
import glob
artifact_files = sorted(glob.glob('research_state/universe_frontier_advance_v*.json'))
known_ids = set()
known_symbols = {}
for f in artifact_files:
    if 'v71' in f:
        continue
    with open(f) as fp:
        art = json.load(fp)
    for c in art.get('candidates_discovered_delta', []):
        known_ids.add(c['id'])
        known_symbols.setdefault(c['symbol'], []).append(c['id'])
    for c in art.get('duplicates_skipped', []):
        known_ids.add(c['id'])
        sym = c.get('symbol')
        if sym:
            known_symbols.setdefault(sym, []).append(c['id'])

known_count = len(known_ids)  # should be 1491

# Deduplicate window
candidates_delta = []
duplicates_skipped = []
symbol_collisions = []

for c in window:
    cid = c['id']
    csym = c['symbol']
    if cid in known_ids:
        duplicates_skipped.append({
            'id': cid,
            'rank': c['rank'],
            'reason': 'already in known-id union'
        })
    else:
        # Check symbol collision with known symbols
        if csym in known_symbols:
            symbol_collisions.append({
                'symbol': csym,
                'new_id': cid,
                'existing_id': known_symbols[csym][0]
            })
        candidates_delta.append({
            'id': cid,
            'rank': c['rank'],
            'name': c['name'],
            'symbol': csym,
            'status': 'rank_unverified_discovery_only'
        })
        # Add to known for subsequent collision checks within window
        known_ids.add(cid)
        known_symbols.setdefault(csym, []).append(cid)

# Build artifact
artifact = {
    "artifact_id": "EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V71",
    "schema_version": "1.0",
    "program_id": "EBCR-001",
    "created_at_utc": retrieval_utc,
    "task_activation": 3648,
    "purpose": "universe_frontier_advance",
    "prior_artifact": "EBCR-001-UNIVERSE-FRONTIER-ADVANCE-V70",
    "source": {
        "endpoint": "https://api.coinpaprika.com/v1/coins",
        "retrieved_at_utc": retrieval_utc,
        "response_sha256": response_sha256,
        "total_items_in_response": total_items,
        "ranked_items_in_response": ranked_items
    },
    "frontier_state": {
        "rank_window_scanned": [1776, 1800],
        "known_ids_before_dedup": known_count,
        "items_in_rank_window": len(window),
        "net_new_candidates": len(candidates_delta),
        "duplicates_skipped_count": len(duplicates_skipped),
        "symbol_collisions_count": len(symbol_collisions)
    },
    "discovery_method": "coinpaprika_rank_descending",
    "candidates_discovered_delta": candidates_delta,
    "duplicates_skipped": duplicates_skipped,
    "symbol_collisions": symbol_collisions,
    "cursor": {
        "discovered_id_count": known_count + len(candidates_delta),
        "top_rank_covered": 1800,
        "next_batch_start_rank": 1801,
        "next_batch_end_rank": 1825,
        "rank_frontier_exhausted": False
    }
}

# Write artifact
output_path = 'research_state/universe_frontier_advance_v71.json'
with open(output_path, 'w') as f:
    json.dump(artifact, f, indent=2)

# Compute artifact sha256
with open(output_path, 'rb') as f:
    artifact_sha256 = hashlib.sha256(f.read()).hexdigest()

print(f"Artifact written: {output_path}")
print(f"Artifact SHA256: {artifact_sha256}")
print(f"Retrieval UTC: {retrieval_utc}")
print(f"Response SHA256: {response_sha256}")
print(f"Total items: {total_items}")
print(f"Ranked items: {ranked_items}")
print(f"Known IDs before dedup: {known_count}")
print(f"Window items: {len(window)}")
print(f"Net new candidates: {len(candidates_delta)}")
print(f"Duplicates skipped: {len(duplicates_skipped)}")
print(f"Symbol collisions: {len(symbol_collisions)}")
print(f"Cursor discovered_id_count: {artifact['cursor']['discovered_id_count']}")

for d in duplicates_skipped:
    print(f"  DUP: Rank {d['rank']} {d['id']} ({d['reason']})")
for sc in symbol_collisions:
    print(f"  SYM COLLISION: {sc['symbol']} new={sc['new_id']} existing={sc['existing_id']}")