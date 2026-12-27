# iPhone Video Bitrate Dataset (2026)

Structured benchmark estimates of real-world video storage footprints (`MB/min` and `GB/hour`) across **iPhone 13 through iPhone 18 Pro Max** running iOS 26 / iOS 27 — covering H.264, HEVC (H.265), 4K 120fps Dolby Vision HDR, Spatial Video (1080p30), and Apple ProRes Log.

> **Disclaimer:** File sizes vary based on scene motion, lighting, noise, and codec bitrate allocation. Figures represent typical real-world camera-roll averages for storage budgeting.

## Quick Summary (Estimated MB / Minute)

| Format / Mode | Codec | Typical Models | Est. MB / Min | 10 Min | 1 Hour |
|---|---|---|---|---|---|
| 1080p 30fps | HEVC | iPhone 13–18 | ~60 MB | ~0.59 GB | ~3.5 GB |
| 1080p 60fps | HEVC | iPhone 13–18 | ~95 MB | ~0.93 GB | ~5.6 GB |
| 1080p 30fps Spatial | MV-HEVC | iPhone 15 Pro–18 Pro | ~130 MB | ~1.27 GB | ~7.6 GB |
| 4K 24fps | HEVC | iPhone 13–18 | ~135 MB | ~1.32 GB | ~7.9 GB |
| 4K 30fps | HEVC | iPhone 13–18 | ~170 MB | ~1.66 GB | ~10.0 GB |
| 4K 60fps | HEVC | iPhone 13–18 | ~400 MB | ~3.91 GB | ~23.4 GB |
| 4K 120fps Dolby Vision | HEVC HDR | iPhone 16 Pro–18 Pro | ~720 MB | ~7.03 GB | ~42.2 GB |
| 4K 30fps ProRes | ProRes 422 HQ | iPhone 13 Pro–18 Pro | ~3,000 MB | ~29.3 GB | ~175.8 GB |
| 4K 60fps ProRes | ProRes 422 HQ | iPhone 15 Pro–18 Pro | ~6,000 MB | ~58.6 GB | ~351.6 GB |

## Repository Structure

- `data/iphone_video_bitrates_2026.csv` — Flat tabular dataset for pandas / Excel / BI tools.
- `data/iphone_video_bitrates_2026.json` — Structured JSON schema with realistic HEVC compression ratios.
- `scripts/estimate_savings.py` — Zero-dependency Python CLI calculator reading the JSON dataset.

## Usage

```bash
python scripts/estimate_savings.py --mode 4k_120fps_dv --minutes 45 --reduction 0.70
```

## Related Browser & iOS Tools

- **Interactive 4K Storage Calculator (client-side, zero upload):** [maxsafetycleaner.com/tools/4k-video-storage-calculator/](https://maxsafetycleaner.com/tools/4k-video-storage-calculator/)
- **Live Video Compression Simulator:** [maxsafetycleaner.com/tools/iphone-video-compression-preview/](https://maxsafetycleaner.com/tools/iphone-video-compression-preview/)
- **On-Device iOS Utility:** MaxSafety AI Cleaner — local HEVC video compression, AI similar/blurry grouping with Favorites protection, Swipe Sorter, and PIN Secret Vault.

## License

MIT — feel free to cite, fork, or build storage planners using this dataset.
