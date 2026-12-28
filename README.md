# Snowbreak-AnitAmend

[![build](https://img.shields.io/badge/build-passing-brightgreen.svg)](https://github.com/ahalpha/Snowbreak-AnitAmend/releases/latest)

Snowbreak: Containment Zone Anti Amend / Censorship Mod

> [!IMPORTANT]
> Please assess and assume any potential risk of account suspension yourself.
>
> 请自行评估并承担可能的封号风险。
> 
> To avoid unnecessary impact, it is not recommended to promote or advertise any mods on official public platforms.
>
> 为避免不必要的影响，不建议在正式的公开平台进行宣传或推广模组。
>
> This mod is fan-made unofficial content and is not directly affiliated with the game’s official developers/publisher.
>
> 此模组为玩家自制的非官方内容，与游戏官方无直接关联。

---

**English** | [简体中文](/.docs/README.zh-CN.md)

## Info

### Game version 3.6.0.227 (2026-12-16 update)

The 2026-12-16 update replaced roughly 9,800 existing UI, spine, character and plot assets in place, added new December-only sprites, and changed the `amend_CGSpine.txt` / `amend_Spine.txt` keys. The separate Riki table patch is therefore no longer used: the Basic module now performs the `Iterative/` + `*_a` resource remapping, the Riki CG runtime fix, and the post-update table handling itself.

For a 3.6.0.227 install, the release also includes a rollback of the assets that the update replaced in place (extracted from the previous official packages) and keeps the official December content. See [Rebuilding for 3.6.0.227](#rebuilding-for-360227) for the build script.

#### Installation (Windows, 3.6.0.227)

1. Close the game. Back up and remove any old `Patch_Xpand_AntiAmend_*` packages from `Game/Content/Paks/Mods`, `~mods` and `~ix`. The old `Riki-Universal` package must not be used with this version (its full-table override conflicts with the updated resource table). Keep all official `PAK_*`, `APP_Game_*` and `Patch_*` packages in place.
2. Copy the seven `Patch_Xpand_AntiAmend_*_101_P.pak` files into `Game/Content/Paks/~ix/` (create the folder if needed). `~ix` is mounted last, so these packages take priority over the official update packages.
3. Make sure `localization = 1` is set in `localization.txt` (in the `game` folder of the launcher install, or `steamapps/common` for the Steam install), then start the game normally.

Known issues that are **not** caused by the mod in 3.6.0.227: the official packages do not contain `/Game/Startup/UI/Picture/pic_login_dlc25_01` and `/Game/UI/Picture/Dungeons/gui_dungeonsrole02_other002_01`; these requests fail in the unmodified game and only produce log warnings.

### Platform
Please refer to the mod file name:

- **Universal** — Compatible with all platforms
- **WindowsNoEditor** — Windows textures (DXT1/DXT5/BC7), intended for use on Windows only
- **MobileASTC** — iOS and Android (`Android_ASTC`): the same assets with all DXT/BC textures converted to ASTC 4x4, preserving the original mip chains

### Patch Types

#### Basic — Basic Patch
Includes a necessary [`.lua`](https://github.com/ahalpha/Snowbreak-AnitAmend/blob/master/Basic-Universal/ExtractedAssets/Game/Content/Script/Resource/ResourceAmend.lua) file used to patch certain variables in order to enable basic resource mapping and remove restrictions.

- [x] Includes newer skin patches
- [x] Includes most portrait/illustration patches
- [x] Includes buttock and breasts physics effect patches
- [x] Removes restrictions in interaction and other interfaces
- [x] Includes the 3.6.0.227 runtime compatibility layer (`Iterative/` / `*_a` remapping, Riki CG runtime fix, missing resource IDs)
- [x] Includes the Riki gallery runtime fix (the separate Riki package is deprecated)

#### Model — Model Patch
Used on top of the Basic Patch. This patch keeps the file size reduced while restoring almost all character 3D models.

- [x] Includes model patches for default outfits and skins
- [x] Includes model patches for dormitory and bath towel outfits
- [x] Includes model patches for character skill and ultimate models

#### 2D — Illustration Patch
Used on top of the Basic Patch. Patches necessary static images, including tutorial images, illustrations, and Live2D portraits.

- [x] Includes CG & illustration patches
- [x] Includes Live2D portrait patches
- [x] Includes tutorial image patches
- [x] Includes game entry loading image patches

#### Login — Login Screen Patch
Used to change the static login screen into a dynamic one.

- [x] Includes the 3.6 login screen patch

#### Plot — Story Patch
Used to patch story-related content.

- [x] Includes patches for some main story content
- [x] Includes patches for some character stories
- [x] Includes patches for some affection stories
- [x] Supports multilingual text

#### Scene — Interactive Scene Patch
Used to patch content related to interactive scenes.

- [x] Includes patches for, but not limited to, `certain scenes where the camera cannot be rotated`

#### House — Dormitory Patch
Used to patch dormitory-related content.

- [x] Includes bath event patches
- [x] Includes spa model patches
- [x] Includes Vidya furniture animation patches

#### Riki — Gallery Patch (deprecated, built into Basic)
Riki gallery fixes are now applied at runtime by the Basic module, using the current game's `resource.txt`, `Riki.txt` and `amend_CGSpine.txt`. Do not install the old `Riki-Universal` package: its complete resource-table override would hide newer records added by game updates.

*Currently, the above 7 patch types are available here. Riki is no longer a separate package.*

## Rebuilding for 3.6.0.227

The checked-in `RawAssets` contain the modded assets, but the 3.6.0.227 packages also need the previous-stock versions of the assets that `Patch_UFS_12` / `Patch_NonUFS_12` replaced in place. `tools/build_36227.py` rebuilds all seven overlay packages from a local 3.6.0.227 installation:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe tools\build_36227.py --paks "D:\Program Files (x86)\SeasunCBJQos\Game\cbjq\game\Game\Content\Paks" --out .dist-36227
```

The script reads the installed official packages only, writes the seven `Patch_Xpand_AntiAmend_*_101_P.pak` files to `.dist-36227/~ix`, and can be run against either the launcher or the Steam installation. It keeps the official December content (`House.lua`, dorm UI, gacha, two videos and the new `amend_*` tables), rolls back the roughly 9,800 in-place replaced assets, and re-links the new December sprite frames to private texture copies under `AAExtras` (104 atlas files in total).

### Mobile — iOS and Android (ASTC 4x4, original mip chains preserved)

iOS cannot read the DXT1/DXT5/BC7 textures used by the Windows 2D and Model modules. The Android client is cooked as `Android_ASTC` (`PF_ASTC_*`) and uses the same ASTC 4x4 format family. Following the approach from [auiphc's PR #8](https://github.com/ahalpha/Snowbreak-AnitAmend/pull/8) (UE4-DDS-Tools + astc-encoder + ASTC DDS injection), the release also provides mobile 2D and Model packages:

- `Patch_Xpand_AntiAmend_2D-MobileASTC-part1_101_P.pak`
- `Patch_Xpand_AntiAmend_2D-MobileASTC-part2_101_P.pak`
- `Patch_Xpand_AntiAmend_Model-MobileASTC_101_P.pak`
- `Patch_Xpand_AntiAmend_2D-MobileASTC-6x6_101_P.pak` — compact Android-repack variant (6x6, single-mip)

The 2D module is split into two parts because GitHub release assets are capped at 2 GiB (each part is ~1.1 GiB); **both parts are required**. Together they contain the same 8,740 / 1,748 entries as the Windows packages, with all 2,421 DXT/BC texture uassets converted to `PF_ASTC_4x4`. The five `-Universal` packages (Basic, House, Login, Plot, Scene) are platform-independent and shared by Windows, iOS and Android.

**Mip preservation (2026-12-28).** The earlier mobile build exported only the top mip and regenerated the mip chain with texconv. On alpha-cutout Model textures the regenerated mips differed strongly from the official data (e.g. `girl015_04_body01_d`: mip1 RGB mean difference 16.5; after per-mip conversion 0.4). The pipeline now exports the original DDS and converts **each original mip separately** to ASTC (`tools/mobile/mip_preserving_encode.py`). 2D textures are single-mip, matching the original data. This is a quality fix only: it is **not** the cause of the `队员欣赏` viewer model misalignment reported on Android. That issue affects the viewer/main-interface/interaction models (which use the high-detail `_h_`/viewer SKMs) while in-level models look correct; an attempt to fix it by dropping all Windows-cooked skeletal meshes from the mobile Model made anti-censorship fail everywhere and was reverted. The full model rollback is kept for now; the viewer fix will use Android-cooked old viewer meshes (Android files requested from the reporter).

**iOS install (3.6.0.227):**

1. In the iOS Files app open **On My iPhone → 尘白禁区** (the game's document root).
2. Go into **`Engine/Content/Paks/`**. Create `Paks` if it does not exist; the name must be exactly `Paks` with no leading space (some older guides mention `Paks/mods`; on 3.6 iOS put the files directly in `Engine/Content/Paks`).
3. Put the eight mobile packages — 5 Universal + 2D part1/part2 + Model-MobileASTC — directly into that `Paks` folder. This is not the Windows `Game/Content/Paks/~ix` path.
4. If it has no effect, make sure the old switch is on: `localization = 1` in `localization.txt` (game root), then restart. Remove any old Riki / WindowsNoEditor 2D/Model paks.

**Android install without root — repack the official APK:**

Android's client is `Android_ASTC` (`PF_ASTC_*`), so the same mobile packages apply, but without root the system will not let you write mods into the official app's OBB. The root-free method is to repack the official APK:

1. Take the official Android APK; `assets/main.obb.png` is a stored ZIP (UE4 OBB) containing `Game/Content/Paks/*-Android_ASTC.pak`.
2. Using Python `zipfile` / `apktool` and the Android SDK build-tools (`zipalign`, `apksigner`) — or let an AI coding agent write the script — add the 5 Universal + Model-MobileASTC + **`2D-MobileASTC-6x6`** (ASTC 6x6 single-mip, ~1.52 GB) to `Game/Content/Paks/mods/` inside the OBB. Keep the APK ZIP32, the OBB stored, and the total APK under 4 GiB (the 4x4 2D is too large for that budget).
3. Run `zipalign -p 4` and re-sign with a new keystore using `apksigner` (v1 + v2 + v3 enabled).
4. Because the certificate changes, uninstall the original app first (this clears its data/downloaded resources), then install the repacked APK. No root is needed.

### Rebuilding the mobile (ASTC) packages

After building the Windows packages into `.dist-36227/~ix`:

```powershell
.\.venv\Scripts\python.exe tools\mobile\ensure_deps.py
.\.venv\Scripts\python.exe tools\mobile\build_mobile_36227.py --windows-dist .dist-36227/~ix --jobs 12
```

`ensure_deps.py` downloads UE4-DDS-Tools v0.6.1 and astc-encoder 5.4.0 into `.mobile-deps/` and verifies their SHA-256. `build_mobile_36227.py` unpacks 2D and Model, finds every uasset containing `PF_DXT*` or `PF_BC*`, exports the **original DDS with all mips**, converts every original mip separately to ASTC (`mip_preserving_encode.py`), re-injects it, keeps non-texture assets unchanged, and writes the MobileASTC packages (2D is split automatically at 1900 MiB) plus the five shared Universal packages, `mobile_build_report.json` and `SHA256SUMS-mobile.txt` to `.dist-36227-mobile/~ix`. The script fails verification if any DXT/BC texture remains. Options: `--jobs`, `--threads`, `--block-size`, `--quality`, `--max-part-mib`, `--deps`, `--work`.

## Build

1. Install [Unreal Engine](https://www.unrealengine.com/download).  
   *You can choose the same **4.26** version as the game, or a newer **5.5** version.*  
   *This project only requires `UnrealPak.exe` during the build process.*

2. Clone this repository.

```bash
git clone https://github.com/ahalpha/Snowbreak-AnitAmend.git
```

3. Use `UnrealPak.exe` to package the assets into `.pak` files. You may refer to the example script below.

> [!NOTE]
> The manual UnrealPak script packs the repository `RawAssets` only. For a 3.6.0.227 release, use [Rebuilding for 3.6.0.227](#rebuilding-for-360227) so the in-place update rollback and December sprite redirects are included.

<details>
<summary>View example script</summary>

#### [!] Before using it, please change `$UnrealPakPath` to the path of your own installed `UnrealPak.exe`.

#### [!] After running this script, all build outputs will be generated in the `.dist/` directory.

``` powershell
$UnrealPakPath = "C:\Program Files\Epic Games\UE_4.26\Engine\Binaries\Win64\UnrealPak.exe"

$ErrorActionPreference = "Stop"

$patchNames = @(
    "2D-WindowsNoEditor",
    "Basic-Universal",
    "House-Universal",
    "Login-Universal",
    "Model-WindowsNoEditor",
    "Plot-Universal",
    "Scene-Universal"
)

$rootDir = $PSScriptRoot
$distDir = Join-Path $rootDir ".dist"
$listDir = Join-Path $distDir "_paklists"

New-Item -ItemType Directory -Force -Path $distDir | Out-Null
New-Item -ItemType Directory -Force -Path $listDir | Out-Null

foreach ($patchName in $patchNames) {
    Write-Host "Packing patch: $patchName"

    $sourceGameDir = Join-Path $rootDir "$patchName/RawAssets/Game"

    $pakFile = Join-Path $distDir "Patch_Xpand_AntiAmend_${patchName}_100_P.pak"
    $responseFile = Join-Path $listDir "${patchName}.txt"

    $sourceRootFull = (Resolve-Path $sourceGameDir).Path

    $lines = New-Object System.Collections.Generic.List[string]

    Get-ChildItem -Path $sourceRootFull -Recurse -File | ForEach-Object {
        $fileFullPath = $_.FullName

        $relativePath = $fileFullPath.Substring($sourceRootFull.Length).TrimStart('\', '/')
        $relativePath = $relativePath -replace '\\', '/'

        $pakPath = "../../../Game/$relativePath"

        $src = $fileFullPath -replace '\\', '/'
        $line = "`"$src`" `"$pakPath`""

        $lines.Add($line)
    }

    $utf8NoBom = New-Object System.Text.UTF8Encoding($false)
    [System.IO.File]::WriteAllLines($responseFile, $lines, $utf8NoBom)

    if (Test-Path $pakFile) {
        Remove-Item $pakFile -Force
    }

    & $UnrealPakPath $pakFile "-Create=$responseFile" -compress "-compressionformat=Oodle"

    if ($LASTEXITCODE -ne 0) {
        throw "UnrealPak failed: $patchName"
    }

    Write-Host "Done: $pakFile"
    Write-Host ""
}

Write-Host "All patches finished."
```

</details>
