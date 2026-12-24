# GitHub - xmoezzz/ethornell-rs at 957c0ee3598bfb794cceabb6de46e218224e7f08 · GitHub

## 资料卡片

- 原始网址：https://github.com/xmoezzz/ethornell-rs/tree/957c0ee3598bfb794cceabb6de46e218224e7f08
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:12.442401+00:00
- 内容校验：c660d988525886fc90cb026002fe27143b647833feabc739f035ca345dcdc6d2

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/sources.md](../sources.md)

## 提取内容

Latest commit
History
530 Commits
.cargo
.github/workflows
crates
icon
images
platform
src
.gitignore
Cargo.lock
Cargo.toml
LICENSE
README.md
ethornell-rs
ethornell-rs is a reimplementation of the Ethornell / BURIKO General Interpreter (a.k.a. "BGI") visual novel engine.
Desktop
千の刃濤、桃花染の皇姫 体験版 (BGI 1.622), title screen.
Desktop
Character sprites, face window and message window.
Web
The same game in Chrome (WebAssembly, WebGL2).
The runtime detects the native game identifier from the comparison in
system.arc:ipl._bp. If detection is unavailable, the identifier falls back to
Tayutama2TV. For example:
cargo run -p ethornell-cli -- run --game /path/to/game
--game locates the resource archives, loose files, and user data.
Movie playback includes MPEG/BMV and MP4. MP4 supports H.264, VP9 and AV1 video
with AAC-LC audio through Rust decoders. No additional feature flags are needed.
Without arguments (a double-click), ethornell asks for the game folder;
ethornell /path/to/sun_flower plays it directly.
Builds for Windows (x86_64), Linux (x86_64 and AArch64),
macOS (a universal Ethornell.app), Android (APK), iOS (unsigned IPA), the
web (a static page), Nintendo Switch (NRO) and PS Vita (VPK) are published on
GitHub Releases.
The pre-release entry follows main; v* tags publish versioned releases.
See platform/ for building and using each platform,
including the Android and iOS apps and the console ports.
The window uses the game's icon from icon.png, an .ico file, or the icon
resources embedded in its Windows executable, in that order.
Game configuration
An optional config.toml sits in the game directory beside its ARC files.
For a translation with GBK BCS strings and CP932 system files, use this example.
[game]
system_nls = "sjis"
nls = "gbk"
system_nls is the default code page for system script strings and archive
entry names. It defaults to sjis (CP932).
nls is the code page for the BCS string pool. It inherits system_nls when
omitted. Use one encoding for the entire pool.
Both keys accept sjis, gbk, and utf8. On Android and iOS, the launcher's
GBK preference supplies a per-game fallback when nls is omitted. A value in
config.toml takes precedence. See ADR 0009
for details.
When an executable cannot identify the native API set, the engine can use
BP scripts to select one. After a successful VM startup, the engine saves
the result as api-profile-<fingerprint>.toml in the writable user data
directory. The filename identifies the analyzed BP scripts and the analysis
revision. The file contains the selected api-set ID. See
ADR 0010 for platform paths.
When several API sets fit the scripts, you can select a verified one in the
game's config.toml. For Wonderful Everyday Steam build 2269636 discussed in
#159, add this setting to
the existing [game] table.
[game]
api-set = "anipani"
The engine checks the setting against the BP scripts. A confirmed executable
or resource profile takes precedence.
Claims
This project belongs to CrySirror project, which is a unified engine backend for visual novels and 3D games.
Bug fixes and improvements for the original Ethornell / BURIKO General Interpreter (a.k.a. "BGI") engine is acceptable in this repository.
If you want to support a new platform (e.g. game console), please create an issue or pull request in the CrySirror repository instead of this one.
License
Licensed under the Mozilla Public License 2.0.
About
ethornell-rs is a reimplementation of the Ethornell / BURIKO General Interpreter (a.k.a. "BGI") visual novel engine.
Topics
bgiengineethornellgalgamereverse-engineeringvisual-novelvisual-novel-engine
Resources
Readme
License
Activity
Stars
47 stars
Watchers
2 watching
Forks
25 forks
Report repository
Releases
Packages
Contributors
Languages

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

