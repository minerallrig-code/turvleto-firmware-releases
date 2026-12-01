# Turvleto Firmware Releases

Public distribution repository for signed-by-checksum ESP32-S3 firmware releases.

## Device
- Board: Waveshare ESP32-S3-Touch-AMOLED-1.75C
- Project: KeyPet / Turvleto AI Assistant
- Application image: `keypet.bin`
- OTA layout: `ota_0` and `ota_1`, 4 MiB each

## Release layout
Each GitHub Release must contain:
- `keypet.bin` — ESP-IDF application image only (not a merged flash image)
- `manifest.json` — version, board, image URL, byte size, SHA-256 and minimum supported version

The device fetches the manifest over HTTPS and must verify image size and SHA-256 before committing the OTA update. The manifest checksum detects corruption; it is not a cryptographic signature. For stronger authenticity, add signed manifests and a pinned public verification key before broad deployment.

## Publish a release
1. Build the firmware from the private source repository with the OTA implementation enabled.
2. Check that the image targets ESP32-S3 and is smaller than 4 MiB.
3. Create a GitHub Release tag such as `v1.1.1`.
4. Attach `keypet.bin`.
5. Generate `manifest.json` from the exact binary checksum and upload it to the same release.
6. Verify the manifest and asset URLs are publicly downloadable.

Do not upload source archives, secrets, Wi-Fi credentials, API keys, or private configuration here.

## Current status
Repository initialized for OTA distribution. No OTA-capable image is published yet.
