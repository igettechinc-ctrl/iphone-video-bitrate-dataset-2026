#!/usr/bin/env python3
"""Zero-dependency CLI estimator for iPhone video storage & HEVC savings."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "iphone_video_bitrates_2026.json"


def main() -> int:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    modes = {m["mode_id"]: m for m in data["modes"]}

    parser = argparse.ArgumentParser(description="Estimate iPhone video size and HEVC savings.")
    parser.add_argument("--mode", default="4k_60fps_hevc", choices=sorted(modes.keys()))
    parser.add_argument("--minutes", type=float, default=60.0)
    parser.add_argument("--reduction", type=float, default=None, help="Override savings ratio (e.g. 0.70)")
    args = parser.parse_args()

    spec = modes[args.mode]
    cut = args.reduction if args.reduction is not None else spec["typical_hevc_savings_pct"] / 100.0
    raw_mb = spec["mb_per_min"] * args.minutes
    raw_gb = raw_mb / 1024.0
    est_gb = raw_gb * (1.0 - cut)
    saved_gb = raw_gb - est_gb

    print(f"Mode:      {args.mode} ({spec['codec']}, {spec['mb_per_min']} MB/min)")
    print(f"Duration:  {args.minutes:.1f} min")
    print(f"Raw Size:  {raw_gb:.2f} GB ({raw_mb:.0f} MB)")
    print(f"After HEVC ({int(cut * 100)}% cut): {est_gb:.2f} GB")
    print(f"Reclaimed: {saved_gb:.2f} GB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
