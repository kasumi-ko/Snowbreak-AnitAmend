# Mobile (iOS / Android_ASTC) 3.6.0.227 build

These tools convert the Windows `2D-WindowsNoEditor` and `Model-WindowsNoEditor`
packages from `tools/build_36227.py` into mobile **ASTC 4x4** packages.
The approach follows [auiphc's PR #8](https://github.com/ahalpha/Snowbreak-AnitAmend/pull/8),
extended to the 3.6.0.227 rollback build and to Android's `Android_ASTC` format.

**Mobile Model excludes Windows-cooked meshes (2026-12-28 feedback):** the Windows
Model package rolls back 249 Windows-cooked skeletal mesh/skeleton uassets plus
viewer DataAssets. Those Windows meshes render with mis-aligned parts on Android
(the reported "模型错位" on 10 outfits all had only old Windows meshes/DataAssets
rolled back; their textures are not in the mod). The mobile builder therefore
drops real skeletal mesh/skeleton assets under `Characters/`, `Props/` and
`Effects/` from the mobile Model package while keeping textures, viewer
DataAssets and other platform-independent assets.

**Mip preservation:** the first mobile release regenerated the mip chain from the
top mip with texconv. On alpha-cutout Model textures that produced lower mips very
different from the official data (e.g. `girl015_04_body01_d` mip1 RGB mean
difference 16.5 vs 0.4 after per-mip conversion). The pipeline now exports the
**original DDS with all mips** and converts every original mip separately to ASTC
(`mip_preserving_encode.py`). 2D textures are single-mip in the original data and
stay single-mip. Mip preservation fixed the lower-mip error, but it was not the
cause of the viewer model misalignment.

## Files

| File | Purpose |
| --- | --- |
| `ensure_deps.py` | Download + SHA-256-verify UE4-DDS-Tools v0.6.1 and astc-encoder 5.4.0 into `.mobile-deps/` |
| `build_mobile_36227.py` | Unpack 2D/Model, convert DXT/BC uassets in parallel (mip-preserving), drop Windows-cooked meshes from mobile Model, pack and verify |
| `mip_preserving_encode.py` | Convert every mip of an original DDS separately to ASTC (used by default) |
| `inject_astc.py` | Change pixel format to `PF_ASTC_4x4` and inject the ASTC DDS (adapted from PR #8) |
| `build_astc_mip_dds.py` | Legacy helper from PR #8 (regenerates mips from a TGA); not used by the current pipeline |

## Usage

```powershell
# after tools/build_36227.py produced .dist-36227/~ix
.\.venv\Scripts\python.exe tools\mobile\ensure_deps.py
.\.venv\Scripts\python.exe tools\mobile\build_mobile_36227.py --windows-dist .dist-36227/~ix --jobs 12
```

Options: `--out` (default `.dist-36227-mobile`), `--deps` (default `.mobile-deps`),
`--work`, `--block-size` (default `4x4`), `--quality` (default `medium`),
`--jobs`, `--threads`, `--force`, `--limit` (testing), `--max-part-mib` (default 1900).

GitHub release assets are limited to 2 GiB. When a mobile module pak is larger
than `--max-part-mib`, it is balanced and packed into `...-MobileASTC-part1_101_P.pak`,
`...-part2...` parts; all parts go into the same place. With single-mip 2D the
2D module is ~2.2 GiB, so it becomes two ~1.1 GiB parts; Model is a single pak.

Output: `.dist-36227-mobile/~ix/` with the 2D parts, `Model-MobileASTC`, the five
shared Universal paks, plus `mobile_build_report.json` and `SHA256SUMS-mobile.txt`.

## What gets converted

2,421 DXT/BC texture uassets: 2,271 in 2D (DXT1/DXT5, all single-mip) and 150 in
Model (BC7/DXT1/DXT5, 1–12 mips). Every one becomes `PF_ASTC_4x4`; each original
mip is decoded and re-encoded separately. Non-texture files are copied byte for byte,
except Windows-cooked skeletal mesh/skeleton files under `Characters/`, `Props/` and
`Effects/`, which are excluded from the mobile Model package (249 uassets / 498
files). The mobile Model pak ends up with 1,250 entries (150 ASTC textures + 386
viewer DataAssets + 10 dorm blueprints + a few material/animation assets), ~214.6 MiB.
A post-build scan asserts that no `PF_DXT*`/`PF_BC*` texture and no Windows mesh
remains in mobile Model and that ASTC is present.
Basic, House, Login, Plot and Scene contain no DXT/BC textures and are shared unchanged.

## iOS install (3.6.0.227)

1. iOS Files app → **On My iPhone → 尘白禁区** (game document root).
2. Go to **`Engine/Content/Paks/`** (create `Paks` if missing; name exactly `Paks`, no
   leading space; some older guides mention `Paks/mods`, on 3.6 iOS put files directly in `Paks`).
3. Put the 8 mobile paks directly there: 5 Universal + 2D part1/part2 + Model-MobileASTC.
4. If not effective, check the old switch `localization = 1` in `localization.txt` (game root)
   and restart; remove old Riki / WindowsNoEditor 2D/Model paks.

## Android install without root — repack the official APK

Android uses `Android_ASTC` (`PF_ASTC_*`) so the same mobile set applies. Without root
you cannot write into the official app's embedded OBB; repack the APK instead:

1. Official APK's `assets/main.obb.png` is a stored ZIP (UE4 OBB) containing
   `Game/Content/Paks/*-Android_ASTC.pak`.
2. With Python `zipfile` / `apktool` + Android SDK build-tools (`zipalign`, `apksigner`) —
   or an AI coding agent writing the script — add 5 Universal + Model-MobileASTC +
   **`2D-MobileASTC-6x6`** to `Game/Content/Paks/mods/` inside the OBB. The 6x6
   single-mip 2D (~1.52 GB) keeps the APK under 4 GiB ZIP32; 4x4 2D is too large.
3. `zipalign -p 4`, then re-sign v1+v2+v3 with a fresh keystore via `apksigner`.
4. Uninstall the original app first (certificate change; clears data/downloaded resources),
   then install the repacked APK. No root needed.

## Requirements

- Windows x64 (the dependency bundle contains Windows Python and astcenc)
- Python 3.10+ with `repak==0.2.3.post1` (from `requirements.txt`)
- ~8 GB free scratch space for unpacked Windows + converted textures
- 24-core machine used ~8–15 minutes with `--jobs 16`

## Attribution

The ASTC conversion concept and initial helpers are from auiphc's
[Snowbreak-AnitAmend PR #8](https://github.com/ahalpha/Snowbreak-AnitAmend/pull/8)
(`ios-support` branch). This directory adapts them for the 3.6.0.227 rollback
packages, adds parallel conversion/resume, mip-preserving conversion, the mobile Model mesh filter, verification
and the shared iOS/Android_ASTC package set.
