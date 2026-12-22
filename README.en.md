<div align="center">

# Plants vs. Zombies Hybrid · Mac / Linux / iPhone

[简体中文](README.md) · [English](README.en.md)

An unofficial port. Play on Mac and Linux without a Windows VM.

[![Release](https://img.shields.io/github/v/release/liiilhhh02/pvz_trans?style=flat-square&label=release&color=3f8f4a)](https://github.com/liiilhhh02/pvz_trans/releases/latest)
[![Stars](https://img.shields.io/github/stars/liiilhhh02/pvz_trans?style=flat-square&color=3f8f4a)](https://github.com/liiilhhh02/pvz_trans/stargazers)

<img src="docs/linux-menu.webp" alt="PvZ Hybrid v0.34 main menu on Linux" width="100%">

<sub>Linux · v0.34</sub>

[Website](https://liiilhhh02.github.io/pvz_trans/) · [Downloads](#downloads) · [How it works](#how-it-works) · [Mac v0.30 screenshot](docs/macos-menu.png)

</div>

## Downloads

| Platform | v0.35 | Install guide (Chinese) |
|---|---|---|
| macOS (Intel 12+ / Apple Silicon 13+) | [DMG · 452 MiB](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.35/PvzHybrid-macOS-universal-v0.35.dmg) | [Installation and first launch](mac/README.md) |
| Linux x86_64 (glibc ≥ 2.34) | [ZIP · 358 MiB](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.35/PvzHybrid-linux-x86_64-v0.35.zip) | [Run or build](linux/README.md) |
| iPhone (iOS 16+) | [Build it yourself](ios/README.md) | Requires a Mac, Xcode, Apple ID and reconstructed Godot project |

[Original Windows / Android builds](https://github.com/liiilhhh02/pvz_trans/releases/tag/v0.35) · [SHA256 checksums](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.35/SHA256SUMS.txt) · [Other versions](https://github.com/liiilhhh02/pvz_trans/releases)

### Quick start

- **Mac:** Open the DMG, drag the game icon on the left into Applications on the right, then launch it from Applications. The app is not notarized; see the [first-launch guide](mac/README.md#首次打开).
- **Linux:** Extract the ZIP and run `./PvzHybrid.x86_64`. Keep the PCK and data folder next to it.
- **iPhone:** Sign the app yourself; no prebuilt IPA is available. A free Apple ID requires [renewal every 7 days](ios/README.md#证书与续签).

The Mac and Linux packages include Godot and .NET. To build v0.35, use the matching Windows ZIP and Android APK.

### Web tools (v0.34)

Compatibility with v0.35 is unverified. Back up your saves before editing. Launch with Python 3 and use them in your browser.

| Tool | Download |
|---|---|
| Save editor | [Save Editor](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.34/PvzHE-SaveEditor-v0.34-web.zip) |
| Level builder | [Level Builder](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.34/PvzHE-LevelBuilder-v0.34-web.zip) |

[How to run the tools and find saves](web-tools/README.md) · [Transfer saves from Windows to Mac](mac/README.md#从-windows-迁移存档)

## Platform status

- macOS: v0.35 includes a shader patch for [missing animation layers](https://github.com/liiilhhh02/pvz_trans/issues/2) and passed launch tests on Apple Silicon and under Rosetta. Occasional startup crashes were reported in v0.30.
- Linux: v0.35 passed a startup and resource loading test on Ubuntu 22.04 with Mesa software rendering. v0.34 completed level 1-1 and reached [1-2](docs/linux-gameplay.webp) on a Linux cloud machine (Mesa software OpenGL).
- iPhone: v0.30 was installed and run on a physical device. v0.35 has not been tested. The mod editor and simulator are not supported.

## How it works

Desktop v0.35 uses the Windows PCK, portable assemblies from the Android APK, Godot 4.8 and .NET 10. Desktop uses CoreCLR; iOS uses NativeAOT. The Mac port marks the assembly as AnyCPU and patches animation-layer visibility in a copy of the PCK.

[Mac migration notes](mac/MIGRATION_NOTES.md) · [Linux build](linux/README.md#构建) · [iOS implementation](ios/README.md#实现说明)

## License

Scripts and documentation are [GPL-3.0-only](LICENSE). The game and third-party tool resources belong to their respective owners and are excluded from this license. Release packages are for personal research by owners of the original game; do not redistribute or use commercially. See [NOTICE](NOTICE).
