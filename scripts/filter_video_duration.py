"""Prepare duration-filtered inputs from a completed CLIP frame manifest."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, required=True, help="Directory holding pairs.json, pairs.csv and media.json")
    parser.add_argument("--manifest", type=Path, required=True, help="Completed run_manifest.json for the source videos")
    parser.add_argument("--max-seconds", type=float, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not math.isfinite(args.max_seconds) or args.max_seconds <= 0:
        parser.error("--max-seconds must be finite and positive")

    pairs_path = args.snapshot / "pairs.json"
    media_path = args.snapshot / "media.json"
    pairs = load_json(pairs_path)
    media = load_json(media_path)
    manifest = load_json(args.manifest)
    if manifest["status"] != "complete":
        raise ValueError("Video durations require a completed source run")
    source_hashes = set(manifest["inputs"].values())
    if {digest(pairs_path), digest(media_path)} - source_hashes:
        raise ValueError("Source pairs or media do not match the duration manifest")
    durations = {row["sha256"]: row["duration"] for row in manifest["videos"]}
    if set(durations) != {row["sha256"] for row in media} or len(durations) != len(manifest["videos"]):
        raise ValueError("Manifest must cover every original video hash exactly once")
    if any(not math.isfinite(value) or value <= 0 for value in durations.values()):
        raise ValueError("Every source video must have a finite positive duration")

    kept_media = [row for row in media if durations[row["sha256"]] <= args.max_seconds]
    keep_ids = {row["candidate_id"] for row in kept_media}
    kept_pairs = [row for row in pairs if row["candidate_id"] in keep_ids]
    retained_issues = {row["issue_url"] for row in kept_pairs}
    if not kept_pairs or len(kept_pairs) != len(kept_media):
        raise ValueError("Filtered pairs and media must form a nonempty one-to-one mapping")
    with (args.snapshot / "pairs.csv").open(newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        fields = reader.fieldnames or []
        kept_csv = [row for row in reader if row["candidate_id"] in keep_ids]
    if {row["candidate_id"] for row in kept_csv} != keep_ids or len(kept_csv) != len(kept_media):
        raise ValueError("Source CSV must contain every retained pair exactly once")

    issue_by_candidate = {row["candidate_id"]: row["issue_url"] for row in pairs}
    audit = {
        "duration_limit_seconds_inclusive": args.max_seconds,
        "duration_source_manifest_sha256": digest(args.manifest),
        "source_unique_recordings": len(durations),
        "excluded_associations": [
            {"issue_url": issue_by_candidate[row["candidate_id"]], "video_sha256": row["sha256"], "duration_seconds": durations[row["sha256"]]}
            for row in media if row["candidate_id"] not in keep_ids
        ],
        "excluded_queries_without_relevant_video": sorted({row["issue_url"] for row in pairs} - retained_issues),
        "retained": {
            "associations": len(kept_pairs),
            "recordings": len({row["sha256"] for row in kept_media}),
            "issues": len(retained_issues),
            "repositories": len({row["repository"].lower() for row in kept_pairs}),
        },
        "source_video_durations_seconds": dict(sorted(durations.items())),
    }

    args.output.mkdir(parents=True, exist_ok=True)
    for name, value in (("pairs.json", kept_pairs), ("media.json", kept_media), ("duration-audit.json", audit)):
        (args.output / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with (args.output / "pairs.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(kept_csv)
    print(json.dumps(audit["retained"]))


if __name__ == "__main__":
    main()
