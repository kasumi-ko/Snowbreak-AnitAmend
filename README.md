# Snowbreak-AnitAmend

[![build](https://img.shields.io/badge/build-passing-brightgreen.svg)](https://github.com/kasumi-ko/Snowbreak-AnitAmend/releases/tag/AntiAmend-3.6.0.227-2026-12-28)

Snowbreak: Containment Zone anti-censorship mod

> [!IMPORTANT]
> Please assess and assume any potential risk of account suspension yourself.
>
> To avoid unnecessary impact, it is not recommended to promote or advertise mods on official public platforms.
>
> This mod is fan-made unofficial content and is not directly affiliated with the game's official developers or publisher.

---

**English** | [简体中文](/.docs/README.zh-CN.md)

## Info

### Game version 3.6.0.227 (2026-12-16 update)

This release supports game version 3.6.0.227. The Basic module handles the updated resource mapping and gallery fixes at runtime; the separate Riki package is retired. The Windows packages include the pre-update versions of assets replaced by the official update while keeping the official December content.

**VER. 3 (2026-12-30):** the mobile Model now includes the remaining interactive-scene body meshes and skeleton data, completing all 14 interaction scenes. The Windows packages are unchanged. [Download VER. 3](https://github.com/kasumi-ko/Snowbreak-AnitAmend/releases/tag/AntiAmend-3.6.0.227-2026-12-28).

#### Installation (Windows, 3.6.0.227)

1. Close the game. Back up and remove any old `Patch_Xpand_AntiAmend_*` packages from `Game/Content/Paks/Mods`, `~mods` and `~ix`. Do not install the old `Riki-Universal` package. Keep all official `PAK_*`, `APP_Game_*` and `Patch_*` packages in place.
2. Copy the seven `Patch_Xpand_AntiAmend_*_101_P.pak` files into `Game/Content/Paks/~ix/` (create the folder if needed). `~ix` has the highest mount priority.
3. Make sure `localization = 1` is set in `localization.txt` (in the `game` folder of the launcher install, or `steamapps/common` for the Steam install), then start the game normally.

### Platform

Packages are named by platform:

- **Universal** — shared by all platforms.
- **WindowsNoEditor** — Windows textures (DXT1/DXT5/BC7).
- **MobileASTC** — iOS and Android (`Android_ASTC`) packages with ASTC 4x4 textures and preserved mip chains.

### Patch Types

#### Basic — Basic Patch
Includes a necessary [`.lua`](https://github.com/ahalpha/Snowbreak-AnitAmend/blob/master/Basic-Universal/ExtractedAssets/Game/Content/Script/Resource/ResourceAmend.lua) file used to patch certain variables in order to enable basic resource mapping and remove restrictions.

- [x] Includes newer skin patches
- [x] Includes most portrait/illustration patches
- [x] Restores butt and breast physics
- [x] Removes restrictions in interaction and other interfaces
- [x] Includes the 3.6.0.227 runtime compatibility layer (`Iterative/` / `*_a` remapping, Riki CG runtime fix, missing resource IDs)
- [x] Includes the Riki gallery runtime fix (the separate Riki package is deprecated)

#### Model — Model Patch
Requires the Basic patch. Restores almost all character 3D models while keeping package size down.

- [x] Includes model patches for default outfits and skins
- [x] Includes model patches for dormitory and bath towel outfits
- [x] Includes model patches for character skill and ultimate models

#### 2D — Illustration Patch
Requires the Basic patch. Patches static images, tutorial images, illustrations and Live2D portraits.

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

- [x] Includes patches for fixed-camera scenes and similar content

#### House — Dormitory Patch
Used to patch dormitory-related content.

- [x] Includes bath event patches
- [x] Includes spa model patches
- [x] Includes Vidya furniture animation patches

#### Riki — Gallery Patch (deprecated, built into Basic)
Riki gallery fixes are now applied at runtime by the Basic module, using the current game's `resource.txt`, `Riki.txt` and `amend_CGSpine.txt`. Do not install the old `Riki-Universal` package: its complete resource-table override would hide newer records added by game updates.

*The packages above cover these seven patch types; Riki is no longer a separate package.*

## Rebuilding for 3.6.0.227

The checked-in `RawAssets` contain the modded assets, but the 3.6.0.227 packages also need the previous versions of assets that `Patch_UFS_12` / `Patch_NonUFS_12` replaced in place. `tools/build_36227.py` rebuilds all seven overlay packages from a local 3.6.0.227 installation:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe tools\build_36227.py --paks "C:\Games\Snowbreak\Game\Content\Paks" --out .dist-36227
```

The script reads the installed official packages only and writes the seven `Patch_Xpand_AntiAmend_*_101_P.pak` files to `.dist-36227/~ix`. It keeps the official December content and rolls back the assets replaced in place by the update. Mobile builds are documented in [tools/mobile/README.md](tools/mobile/README.md).

### Mobile — iOS and Android (ASTC 4x4)

iOS and Android use ASTC textures. The release provides:

- `Patch_Xpand_AntiAmend_2D-MobileASTC-part1_101_P.pak`
- `Patch_Xpand_AntiAmend_2D-MobileASTC-part2_101_P.pak`
- `Patch_Xpand_AntiAmend_Model-MobileASTC_101_P.pak`
- `Patch_Xpand_AntiAmend_2D-MobileASTC-6x6_101_P.pak` — compact Android-repack variant (6x6, single-mip)

The 6x6 package is for repacking the Android APK: the 4x4 2D package would push the APK past the 4 GiB ZIP32 limit, and 2D textures are single-mip anyway. The two 2D parts are both required. Together with the Model package they contain 8,740 2D entries and 1,790 Model entries; all 2,421 DXT/BC texture assets are converted to `PF_ASTC_4x4`, with the original mip chains preserved. The Model package includes the Android viewer meshes and skeleton data required by the main interface and character viewer, plus the remaining interactive-scene body meshes and skeletons; VER. 3 adds 10 interactive body meshes and 10 skeleton pairs. The five `-Universal` packages (Basic, House, Login, Plot, Scene) are shared by Windows, iOS and Android.

**iOS installation (3.6.0.227)**

1. In the iOS Files app open **On My iPhone → 尘白禁区** (the game's document root).
2. Go to **`Engine/Content/Paks/`**. Create `Paks` if it is missing; use exactly that name with no leading space.
3. Copy the eight mobile packages into that folder: 5 Universal + 2D part1/part2 + Model-MobileASTC.
4. If it does not work, set `localization = 1` in `localization.txt` (game root), restart, and remove old Riki / WindowsNoEditor packages.

**Android installation without root — repack the official APK**

The official Android APK stores its OBB as `assets/main.obb.png`, a stored ZIP containing `Game/Content/Paks/*-Android_ASTC.pak`. The root-free method is to repack the official APK:

1. Add the 5 Universal packages, `Model-MobileASTC` and the compact **`2D-MobileASTC-6x6`** package to `Game/Content/Paks/mods/` inside the OBB. Keep the APK in ZIP32 format, the OBB stored, and the total APK under 4 GiB (the 4x4 2D package does not fit this budget).
2. Run `zipalign -p 4`, then re-sign with a new keystore using `apksigner` (v1, v2 and v3).
3. Uninstall the original app first (the signing certificate changes; this clears app data and downloaded resources), then install the repacked APK.
4. With root, you can instead place `Model-MobileASTC` in the game's mods directory while preserving load order.

**Building the mobile packages**

See [tools/mobile/README.md](tools/mobile/README.md) for the ASTC conversion and packaging pipeline.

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
