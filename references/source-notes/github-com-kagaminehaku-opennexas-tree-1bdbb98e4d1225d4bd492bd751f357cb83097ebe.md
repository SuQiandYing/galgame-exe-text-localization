# GitHub - kagaminehaku/OpenNeXAS at 1bdbb98e4d1225d4bd492bd751f357cb83097ebe · GitHub

## 资料卡片

- 原始网址：https://github.com/kagaminehaku/OpenNeXAS/tree/1bdbb98e4d1225d4bd492bd751f357cb83097ebe
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:17.273304+00:00
- 内容校验：1a616e97db71bb258ce1acc6c3e76c3ca2134930ebb86d281aeaadebe3134ccb

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/sources.md](../sources.md)

## 提取内容

Latest commit
History
214 Commits
.github
docs
src
tests
tools
.gitignore
Directory.Build.props
GAMES.md
LICENSE
OpenNeXAS.sln
README.md
THIRD-PARTY-NOTICES.md
build.ps1
OpenNeXAS
An unofficial, open-source player for visual novels made with the NeXAS engine (Giga). It
reads the games' original files (.pac archives, scripts, tables) and runs their scripts with an
engine rewritten from the original executables. There is no emulator and no Windows compatibility
layer.
Releases ·
Compatibility (4 games) ·
Engine notes ·
Tools
Cross-platform: Windows, Linux, macOS and Android, on one C++ engine core
(src/OpenNeXAS.Core).
Original behaviour: the games' own scripts, menus, effects and settings, read from the
original executables.
Compatibility: 3 games play through, one for each NeXAS generation from 2005 to 2009.
Majikoi S (2012) and Majikoi A (2016) play too; BALDR SKY Dive2 is in progress. Full list:
docs/compatibility.md.
OpenNeXAS contains no game data: you need your own copy of the game.
Install
Download the package for your system from
Releases:
System
Package
Notes
Windows x64
-windows-x64.zip
macOS
-macos-arm64.tar.gz (Apple Silicon), -macos-x64.tar.gz (Intel)
only in 0.1.0 for now; not notarized: the first time, allow it in System Settings → Privacy & Security → Open Anyway
Linux x64
-linux-x64.tar.gz
needs a Japanese font (fonts-noto-cjk) and PulseAudio or PipeWire
Android
-android.apk
put each game in /sdcard/OpenNeXAS/<game>; saves and settings are in /sdcard/OpenNeXAS/Saves
Open OpenNeXAS, add a game folder (the one with the game's .pac files), and press Play.
Saves and settings are kept in the folder shown in Settings → Storage. The player looks for
new versions on GitHub; you can turn that off there.
Reporting a bug
Turn on Settings → Storage → Write debug logs, open the game again, and reproduce the problem.
Then attach the debug.log, script.log and perf.log files from the game's save folder. A
crash.log is written there whenever the engine hits an error, with or without debug.
Building
You need the .NET 11 SDK, CMake, a C++17 compiler and zlib (on Windows, Visual Studio and vcpkg).
.\build.ps1 -Configuration Release # Windows: core + player
.\build.ps1 -Configuration Release -Linux # also linux-x64 (through WSL)
.\build.ps1 -Configuration Release -Android # also the APK (Android NDK)
Elsewhere, build the core with CMake (cmake -S src/OpenNeXAS.Core -B build/core && cmake --build build/core --target nexas_core), put the library next to the player, then run
dotnet publish src/OpenNeXAS.Player.Desktop. Pushing a v* tag builds every package and
publishes them (.github/workflows/release.yml).
Document
Contents
docs/compatibility.md
Every game tried, its status and how it was checked; platforms
docs/architecture.md
How the C++ core and the Avalonia player fit together
docs/engine-notes.md
NeXAS formats and behaviour, with the exe addresses they were read from
docs/adding-a-game.md
Checking a new game and adding a generation
docs/tools.md
nexas_tools, nexas_run, sweeps and the reverse-engineering scripts
License
Copyright (C) 2026 kagaminehaku. Licensed under the GNU General Public License v3.0
(LICENSE). Third-party code and libraries: THIRD-PARTY-NOTICES.md.
OpenNeXAS is not affiliated with Giga, the NeXAS engine's developers or any game publisher. All
trademarks belong to their owners. Use it only with games you own.
About
Open-source reimplementation of the NeXAS visual novel engine. Plays your own copies of the games on Windows, macOS, Linux and Android, no original engine needed.
Topics
androidavaloniacpluspluscross-platformcsharpdotnetgame-enginelinuxmacosnativenexasreimplementationvisual-novelvisual-novel-enginewindows
Resources
Readme
License
Activity
Stars
10 stars
Watchers
0 watching
Forks
2 forks
Report repository
Releases
Packages
Contributors
Languages

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

