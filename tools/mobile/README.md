# Mobile (iOS / Android_ASTC) 3.6.0.227 build

These tools convert the `2D-WindowsNoEditor` and `Model-WindowsNoEditor` packages from `tools/build_36227.py` into mobile **ASTC 4x4** packages. The approach follows [auiphc's PR #8](https://github.com/ahalpha/Snowbreak-AnitAmend/pull/8), adapted to the 3.6.0.227 rollback build and Android's `Android_ASTC` format.

The pipeline exports the original DDS data and converts every source mip separately; 2D textures stay single-mip. The five `-Universal` packages are shared unchanged with Windows.

The Model package in the published mobile release also contains the Android viewer meshes and skeleton data used by the main interface and character viewer, plus the remaining interactive-scene body meshes and skeletons. VER. 3 adds 10 interactive body meshes and their 10 skeleton pairs.

## Files

| File | Purpose |
| --- | --- |
| `ensure_deps.py` | Download and SHA-256-verify UE4-DDS-Tools v0.6.1 and astc-encoder 5.4.0 into `.mobile-deps/` |
| `build_mobile_36227.py` | Unpack 2D/Model, convert DXT/BC textures in parallel, pack and verify |
| `mip_preserving_encode.py` | Convert every mip of an original DDS separately to ASTC |
| `inject_astc.py` | Change the pixel format to `PF_ASTC_4x4` and inject the ASTC DDS (adapted from PR #8) |
| `build_astc_mip_dds.py` | Legacy helper from PR #8; not used by the current pipeline |

## Usage

```powershell
# after tools/build_36227.py produced .dist-36227/~ix
.\.venv\Scripts\python.exe tools\mobile\ensure_deps.py
.\.venv\Scripts\python.exe tools\mobile\build_mobile_36227.py --windows-dist .dist-36227/~ix --jobs 12
```

Options: `--out` (default `.dist-36227-mobile`), `--deps` (default `.mobile-deps`), `--work`, `--block-size` (default `4x4`), `--quality` (default `medium`), `--jobs`, `--threads`, `--force`, `--limit` (testing) and `--max-part-mib` (default 1900).

## Output

GitHub release assets are limited to 2 GiB. When a mobile module pak exceeds `--max-part-mib`, it is split into `...-MobileASTC-part1_101_P.pak`, `...-part2...` and so on; all parts belong in the same folder. The output directory contains the 2D parts, `Model-MobileASTC`, the five shared Universal packages, `mobile_build_report.json` and `SHA256SUMS-mobile.txt`. The 6x6 single-mip 2D package used for repacking the Android APK is separate: the 4x4 2D package would exceed the APK's 4 GiB ZIP32 limit, while 2D textures are single-mip anyway.

## What gets converted

There are 2,421 DXT/BC texture assets: 2,271 in 2D (DXT1/DXT5, single-mip) and 150 in Model (BC7/DXT1/DXT5, 1–12 mips). Every texture becomes `PF_ASTC_4x4`, with each original mip decoded and encoded separately. Non-texture files are copied unchanged. A post-build scan checks that no `PF_DXT*`/`PF_BC*` texture remains.

## iOS install (3.6.0.227)

1. In the iOS Files app open **On My iPhone → 尘白禁区** (the game's document root).
2. Go to **`Engine/Content/Paks/`**; create `Paks` if missing, using exactly that name with no leading space.
3. Copy the eight mobile packages into that folder: 5 Universal + 2D part1/part2 + Model-MobileASTC.
4. If it does not work, set `localization = 1` in `localization.txt` at the game root, restart, and remove old Riki / WindowsNoEditor packages.

## Android install without root — repack the official APK

The official APK stores its OBB as `assets/main.obb.png`, a stored ZIP containing `Game/Content/Paks/*-Android_ASTC.pak`.

1. Add the 5 Universal packages, `Model-MobileASTC` and the compact **`2D-MobileASTC-6x6`** package to `Game/Content/Paks/mods/` inside the OBB. Keep the APK in ZIP32 format, the OBB stored, and the total under 4 GiB.
2. Run `zipalign -p 4`, then sign with `apksigner` using a new keystore (v1, v2 and v3).
3. Uninstall the original app first (the certificate changes; this clears app data and downloaded resources), then install the repacked APK.
4. With root, you can instead place `Model-MobileASTC` in the game's mods directory while preserving load order.

## Requirements

- Windows x64
- Python 3.10+ with `repak==0.2.3.post1` (see `requirements.txt`)
- Free scratch space for the unpacked Windows packages and converted textures

## Attribution

The ASTC conversion concept and initial helpers are from auiphc's [Snowbreak-AnitAmend PR #8](https://github.com/ahalpha/Snowbreak-AnitAmend/pull/8) (`ios-support` branch). This directory adapts them for the 3.6.0.227 rollback packages and adds parallel conversion, mip-preserving conversion, verification and the shared iOS/Android_ASTC package set.
