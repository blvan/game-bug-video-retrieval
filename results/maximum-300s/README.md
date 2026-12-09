# Duration-filtered evaluation

The final study uses original videos up to 300 seconds inclusive. See [duration-audit.json](duration-audit.json) for the duration keyed by source video hash and the excluded issue/video pairs. Use the same threshold for the entire candidate pool. An issue leaves the evaluation when it has no eligible relevant recording.

The entries in [pairs.csv](pairs.csv) describe 40 associations between 35 issues and 39 recordings in 13 repositories. [Truncation](truncate/) is the main condition. [Chunking](chunks/) uses the full text in blocks and retains the same videos and queries.

To reproduce from the original local snapshot and completed run manifest:

```bash
python scripts/filter_video_duration.py --snapshot data/expanded \
  --manifest data/experiments/expanded-truncate/run_manifest.json \
  --max-seconds 300 --output data/experiments/maximum-300s
python scripts/prepare_queries.py --input data/experiments/maximum-300s/pairs.json \
  --output data/experiments/maximum-300s/queries.json
for mode in truncate chunks; do
  python scripts/run_retrieval.py --pairs data/experiments/maximum-300s/pairs.json \
    --media data/experiments/maximum-300s/media.json \
    --queries data/experiments/maximum-300s/queries.json \
    --output-dir "data/experiments/maximum-300s/$mode" --text-mode "$mode"
done
```

Use the project CLIP environment with FFmpeg on the path or supply `--ffmpeg`.
