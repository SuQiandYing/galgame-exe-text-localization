# GitHub - xmoezzz/siglus_rs at 2f35771964d44332365dcea6df308482cc07e3b0 · GitHub

## 资料卡片

- 原始网址：https://github.com/xmoezzz/siglus_rs/tree/2f35771964d44332365dcea6df308482cc07e3b0
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:18.659183+00:00
- 内容校验：896d0831e7293192d5199d847fa5eb3742fd86ebaa6f0f289e7814817bd1a645

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/sources.md](../sources.md)

## 提取内容

Latest commit
History
443 Commits
.github/workflows
.vscode
crates
define
docs/adr
icon
images
manual
platform
site
testdata/x
tools
vendor/eluna_rs
.gitignore
Cargo.lock
Cargo.toml
LICENSE-MPL-2.0
README.md
SECURITY.md
main
siglus_rs
siglus_rs is an unofficial full Rust reimplementation of UK2, AVG32, RealLive, and SiglusEngine, with a primary focus on SiglusEngine.
This project is non-commercial and intended for research purposes.
Architectural decisions are recorded in docs/adr.
Accepted decisions describe the intended design, not necessarily implemented features.
Example screenshots
UK2 Engine
1993–1997 · AyPio
Sorcer Kingdom
Title screen.
Sorcer Kingdom
Dialogue scene.
Sorcer Kingdom
Map exploration.
AVG32
1996–2001 · VisualArt's
AIR
The title of AIR.
AIR
Air opening.
Kanon
Kanon opening.
RealLive
2001–2022 · VisualArt's
Little Busters!
A screenshot of Little Busters!
Little Busters!
The baseball minigame in Little Busters! (implemented in bt00.dll)
Tomoyo After: It's a Wonderful Life
The Dungeons & Takafumis minigame in Tomoyo After ~It's a Wonderful Life~ (dt00.dll)
SiglusEngine
2010–now · VisualArt's
macOS
SiglusEngine running natively on macOS.
iOS
SiglusEngine running on iOS.
WebAssembly
SiglusEngine running in a web browser.
Chihaya Rolling WE
Official SiglusEngine benchmark released by Key to measure Rewrite performance.
Summer Pockets REFLECTION BLUE
Key’s expanded version of Summer Pockets, adding new routes and a new heroine.
anemoi
Key’s 2026 romance adventure title.
On game consoles
PS Vita
Summer Pockets REFLECTION BLUE for PS Vita.
Nintendo Switch
Anemoi for Nintendo Switch.
siglus_rs works on a wide range of platforms, including Windows, Linux, macOS, iOS, Android, and WebAssembly.
Platform
Targets
Linux
x86_64, aarch64
FreeBSD
x86_64 (manual builds)
Windows
x86_64, ARM64
macOS
aarch64 app, x86_64 app, universal DMG app bundle
iOS
arm64 device, arm64 simulator, x86_64 simulator
Android
arm64-v8a, x86_64
WebAssembly
wasm32-unknown-unknown
PS Vita
armv7
Nintendo Switch
aarch64
The app launchers (macOS bundle, iOS, Android, WebAssembly) import one game or
many games at once, detect the engine (SiglusEngine, RealLive, AVG32, UK2),
show cover art or the game icon, and let you pick the text encoding for
non-Siglus games. See crates/game_launcher.
Pre-built binaries
See preview releases on GitHub Releases
Android APKs from non-fork pushes and all tag builds use a persistent signing
key. The build aligns the APK, signs it, and verifies its signature before
uploading the siglus-android artifact.
Repository secrets ANDROID_KEY_BASE64 (base64-encoded keystore),
ANDROID_KEY_ALIAS, ANDROID_KEY_PASSWORD, and ANDROID_KEYSTORE_PASSWORD are
required. Missing signing configuration fails the Android job. Keep the same
key for future releases so installed apps can be updated.
Pull requests and branch pushes in forks only check compilation. They upload
siglus-android-unsigned/app-release-unsigned.apk, which is not directly
installable and is never published as a release or rolling pre-release. No
release signing secrets are required for these checks. Forks that publish
tagged releases must configure their own persistent signing key and secrets.
Documentation Availability
API documentation is available at docs
PS Vita port — experimental SiglusEngine player (siglus-psvita.vpk on the releases page); installing it and a game is described there. Roadmap.
Run
cargo run --release -p siglus_scene_vm --bin siglus_engine -- --project-dir ~/Documents/siglus_rs-main/testcase
Closing the desktop game window prefers the game's own exit confirmation.
The engine looks for a unique, parameterless exit action in shared script
commands, the configured cancel-menu scene, and the active title menu's local
button actions. Title actions are available only after the title buttons are
ready. Scripts that require EXCALL menu storage, unsupported or ambiguous
scripts, and already active system menus use the built-in confirmation instead.
An optional #CLOSE_SCENE = "scene_name", label entry in Gameexe.ini overrides
discovery: that scene must handle confirmation and call syscom.end_game on
acceptance; returning resumes the game.
Desktop windows use icon.png, icon.ico, or the first readable .ico file
(in filename order) from the game directory, falling back to the Siglus icon.
The engine uses winit 0.31.0-beta.3 to send window icons directly through
xdg_toplevel_icon_v1 on Wayland compositors that support it. No desktop entry
is generated. Each game retains a separate Wayland application ID.
Community
If you want to join the development and discussion of this project, you can join the following Discord server:
Discord: https://discord.gg/g4rXucPZz3
Personally, I only able to speak English, Chinese, Japanese, and very limited French.
The key.toml configuration file
The key.toml file is used to specify different configuration options for siglus_rs. The file should be placed in the root directory of the game project.
Resource decryption key
This configuration key for this element is key. It is an array of 16 bytes (128 bits) that represents the secondary key.
SiglusEngine games require a secondary key to decrypt protected resources.
siglus_rs can automatically brute-force the secondary key, but if you want specify the key manually, you can create a key.toml file in the game root directory.
There are several practical ways to obtain the key:
Static extraction, when the game executable is not encrypted or obfuscated (recommended). The general idea can be found in this repository:
https://github.com/xmoezzz/siglus_static_key_tool
Dynamic extraction. The general idea can be found in this older repository:
https://github.com/xmoezzz/SiglusExtract
Known-key databases maintained by some extractor tools.
Brute-force will be attempted in the following situations:
If the key is not specified in the key.toml file, siglus_rs will try to brute-force the key.
Users specify a wrong key in the key.toml file. siglus_rs will try to override the key.
If siglus_rs fails to save or overwrite the key.toml file, the engine will still execute.
Trial games may not require a secondary key, and in that case, you can specify all-zero key in the key.toml file. Here is an example of key.toml:
key = [
0x00, 0x00, 0x00, 0x00,
]
String Encryption
This configuration key for this element is override_string_encryption. The value of this key can be xor, none, or mdl. The default value is xor.
In very earlier versions of SiglusEngine, string encryption was not used.
However, in later versions (for the most cases), string encryption is enabled by default.
Explanation of each value:
xor: Enbales the string encryption. This is the default value even if the override_string_encryption key is not specified in the key.toml file.
none: Disables the string encryption. If you are sure that the game does not use string encryption.
mdl: Automatically detects the string encryption method by using the MDL approach (also see the paper: https://arxiv.org/abs/cs/0312044). It does introduce a performance overhead, but IMO, it's minor.
Claims
This project belongs to CrySirror project, which is a unified engine backend for visual novels and 3D games.
Bug fixes and improvements for the siglus engine is acceptable in this repository.
If you want to support a new platform (e.g. game console), please create an issue or pull request in the CrySirror repository instead of this one.
License
This project is licensed under the MPL-2.0 License. See LICENSE for details.
About
siglus_rs is an unofficial Rust implementation and multi-platform port of SiglusEngine, AVG32, UK2, and RealLive.
Topics
avg-gameavg32enginegalgamereallive-enginereverse-engineeringsiglusenginevisual-novelvisual-novel-engine
Resources
Readme
License
Security policy
Activity
Stars
149 stars
Watchers
2 watching
Forks
33 forks
Report repository
Releases
Packages
Contributors
Languages

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

