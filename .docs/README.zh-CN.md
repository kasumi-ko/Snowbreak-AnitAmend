# Snowbreak-AnitAmend

[![build](https://img.shields.io/badge/build-passing-brightgreen.svg)](https://github.com/kasumi-ko/Snowbreak-AnitAmend/releases/tag/AntiAmend-3.6.0.227-2026-12-28)

尘白禁区反和谐模组

> [!IMPORTANT]
> 请自行评估并承担可能的封号风险。
>
> 为避免不必要的影响，不建议在正式的公开平台宣传或推广模组。
>
> 此模组为玩家自制的非官方内容，与游戏官方无直接关联。

---

**简体中文** | [English](/README.md)

## 信息

### 游戏版本 3.6.0.227（2026-12-16更新）

本发布包支持3.6.0.227版本。资源映射与图鉴修正由Basic模块在运行期处理，旧版独立Riki包已弃用。Windows包包含被本次更新原地替换的资源的旧版，同时保留12月官方新增内容。

**VER. 3（2026-12-30）：** 移动端Model补齐互动场景的身体网格与骨架数据，覆盖全部14个互动场景。Windows包未改动。[下载 VER. 3](https://github.com/kasumi-ko/Snowbreak-AnitAmend/releases/tag/AntiAmend-3.6.0.227-2026-12-28)。

#### 安装（Windows，3.6.0.227）

1. 关闭游戏。备份并移除`Game/Content/Paks/Mods`、`~mods`、`~ix`中旧的`Patch_Xpand_AntiAmend_*`包，不要再安装旧版`Riki-Universal`。保留所有官方`PAK_*`、`APP_Game_*`、`Patch_*`包。
2. 将七个`Patch_Xpand_AntiAmend_*_101_P.pak`复制到`Game/Content/Paks/~ix/`（不存在则新建）。`~ix`的挂载优先级最高。
3. 确认`localization.txt`中`localization = 1`（启动器版位于`game`目录，Steam版位于`steamapps/common`），然后正常启动游戏。

### 平台

按文件名区分：

- **Universal** — 所有平台共用。
- **WindowsNoEditor** — Windows贴图（DXT1/DXT5/BC7）。
- **MobileASTC** — iOS与Android（`Android_ASTC`）包，使用ASTC 4x4贴图并保留原mip链。

### 修补类型

#### Basic - 基本修补
内置一个必要的 [`.lua`](https://github.com/ahalpha/Snowbreak-AnitAmend/blob/master/Basic-Universal/ExtractedAssets/Game/Content/Script/Resource/ResourceAmend.lua) 文件，用于修补一些变量以启用基本的资源映射与限制解除。

- [x] 包含较新的皮肤修补
- [x] 包含大多数的立绘修补
- [x] 解除互动等界面限制
- [x] 还原臀部与胸部物理效果
- [x] 包含 3.6.0.227 运行期兼容层（`Iterative/` / `*_a` 还原、图鉴 CG 修正、缺失资源 ID）
- [x] 包含图鉴运行期修正（不再需要单独安装 Riki 包）

#### Model - 模型修补
需要Basic补丁。在控制体积的同时，几乎还原全部角色的3D模型。

- [x] 包含原皮、皮肤的模型修补
- [x] 包含宿舍、浴巾的模型修补
- [x] 包含角色技能、大招模型修补

#### 2D - 立绘修补
需要Basic补丁。修补静态图、教程图、插图与Live2D立绘。

- [x] 包含立绘、静态 CG 修补
- [x] 包含 Live2D 立绘修补
- [x] 包含教程图修补
- [x] 包含进入游戏时的静态图修补

#### Login - 登录界面修补
用于将静态登录界面改为动态。

- [x] 包含 3.6 登录界面修补

#### Plot - 剧情修补
用于修补剧情的相关内容。

- [x] 包含主线剧情修补
- [x] 包含角色剧情修补
- [x] 包含好感剧情修补
- [x] 支持多语言文本

#### Scene - 互动场景修补
用于修补互动场景的相关内容。

- [x] 包含固定视角场景等修补

#### House - 宿舍修补
用于修补宿舍的相关内容。

- [x] 包含洗澡事件修补
- [x] 包含温泉中心的衣服修补
- [x] 包含薇蒂雅家具动画修补

#### Riki - 图鉴修补（已弃用，功能并入 Basic）
图鉴修补现由 Basic 模块在运行期完成，直接使用当前游戏的 `resource.txt`、`Riki.txt` 与 `amend_CGSpine.txt`。请勿再安装旧版 `Riki-Universal` 包：它的整表覆盖会屏蔽游戏更新新增的资源记录。

*以上为七种修补类型；Riki不再作为单独包发布。*

## 为3.6.0.227重新构建

仓库中的`RawAssets`只包含模组资产；3.6.0.227发布包还需要被`Patch_UFS_12`/`Patch_NonUFS_12`原地替换的资源的旧版。`tools/build_36227.py`可从本地3.6.0.227安装目录重建全部七个覆盖包：

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe tools\build_36227.py --paks "C:\Games\Snowbreak\Game\Content\Paks" --out .dist-36227
```

脚本只读取官方包，将七个`Patch_Xpand_AntiAmend_*_101_P.pak`写入`.dist-36227/~ix`；保留12月官方内容并回滚被更新原地替换的资产。移动端构建见[tools/mobile/README.md](/tools/mobile/README.md)。

### 移动端 — iOS与Android（ASTC 4x4）

iOS与Android使用ASTC贴图，发布包提供：

- `Patch_Xpand_AntiAmend_2D-MobileASTC-part1_101_P.pak`
- `Patch_Xpand_AntiAmend_2D-MobileASTC-part2_101_P.pak`
- `Patch_Xpand_AntiAmend_Model-MobileASTC_101_P.pak`
- `Patch_Xpand_AntiAmend_2D-MobileASTC-6x6_101_P.pak` — Android重打包专用紧凑版（6x6、单mip）

6x6包用于重打包Android APK：4x4的2D包会让APK超过4 GiB的ZIP32上限，而2D贴图本身即为单mip。两个2D分卷都必须安装。移动端2D共8,740条目，Model共1,790条目；2,421个DXT/BC贴图资产全部转换为`PF_ASTC_4x4`，并保留原mip链。Model包包含主界面、队员欣赏所需的Android旧版鉴赏网格与骨架数据，以及互动场景的身体网格与骨架；VER. 3补充10个互动身体网格及对应10组骨架。五个`-Universal`包（Basic、House、Login、Plot、Scene）在Windows、iOS、Android共用。

**iOS安装（3.6.0.227）**

1. 打开iOS「文件」App→我的iPhone→尘白禁区（游戏根目录）。
2. 进入`Engine/Content/Paks/`；没有`Paks`就新建，名称必须精确为`Paks`且不能带前导空格。
3. 把8个移动包放入该文件夹：5个Universal+2D part1/part2+Model-MobileASTC。
4. 若无效，确认`localization.txt`（游戏根目录）中`localization = 1`后重启，并移除旧的Riki/WindowsNoEditor包。

**Android免root安装（重打包官方APK）**

官方Android APK的OBB是`assets/main.obb.png`，即stored ZIP，内含`Game/Content/Paks/*-Android_ASTC.pak`。免root安装需要重打包官方APK：

1. 把5个Universal、`Model-MobileASTC`与紧凑版`2D-MobileASTC-6x6`加入OBB内`Game/Content/Paks/mods/`；保持APK为ZIP32、OBB stored、总大小<4 GiB（4x4的2D包放不下）。
2. 执行`zipalign -p 4`，再用新keystore通过`apksigner`重签（v1、v2、v3）。
3. 因签名不同，先卸载原版（会清掉数据和已下载资源），再安装重打包APK。
4. 有root时，可直接把`Model-MobileASTC`放进游戏mods目录并保持读取顺序。

**构建移动端包**

ASTC转换与打包流程见[tools/mobile/README.md](/tools/mobile/README.md)。

## 自行构建

1. 安装任意版本的 [虚幻引擎](https://www.unrealengine.com/download)。  
   *你可以选择与游戏相同的 **4.26** 版本，也可以选择较新的 **5.5** 版本。*  
   *本项目构建过程只需要使用其中的 `UnrealPak.exe`。*
   
2. 克隆本项目。

``` bash
git clone https://github.com/ahalpha/Snowbreak-AnitAmend.git
```

3. 使用 `UnrealPak.exe` 打包资产为 `.pak` ，可参考以下示例脚本。

> [!NOTE]
> 手动 UnrealPak 脚本只打包仓库中的 `RawAssets`。若要生成 3.6.0.227 发布包，请使用上文的 `tools/build_36227.py`，以便包含原地更新回滚和 12 月立绘重定向。

<details>
<summary>查看示例脚本</summary>

#### [!] 使用前请将 `$UnrealPakPath` 修改为你自己安装的 `UnrealPak.exe` 路径。

#### [!] 运行该脚本后，所有构建产物会输出至 `.dist/` 目录中。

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
