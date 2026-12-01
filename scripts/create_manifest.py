#!/usr/bin/env python3
"""Create a manifest for an ESP-IDF application OTA image."""
import argparse
import hashlib
import json
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument("image", type=Path, help="Path to keypet.bin")
p.add_argument("--version", required=True)
p.add_argument("--url", required=True, help="Public HTTPS URL of the release asset")
p.add_argument("--output", type=Path, default=Path("manifest.json"))
p.add_argument("--min-version", default="1.1.0")
p.add_argument("--build", type=int, default=1)
a = p.parse_args()

if not a.image.is_file():
    raise SystemExit(f"image not found: {a.image}")
data = a.image.read_bytes()
if not data or len(data) > 4 * 1024 * 1024:
    raise SystemExit("image must be non-empty and fit the 4 MiB OTA slot")
if not a.url.startswith("https://"):
    raise SystemExit("URL must use HTTPS")

manifest = {
    "schema": 1,
    "project": "turvleto-ai-assistant",
    "version": a.version,
    "build": a.build,
    "board": "waveshare_esp32_s3_touch_amoled_1_75c",
    "chip": "esp32s3",
    "partition": "ota",
    "asset": a.image.name,
    "url": a.url,
    "size": len(data),
    "sha256": hashlib.sha256(data).hexdigest(),
    "min_version": a.min_version,
    "release_notes": ""
}
a.output.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
print(f"Wrote {a.output} ({len(data)} bytes)")
