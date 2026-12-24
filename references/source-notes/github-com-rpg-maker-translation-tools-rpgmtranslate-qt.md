# GitHub - RPG-Maker-Translation-Tools/rpgmtranslate-qt: The fastest and lightest GUI for editing and translating RPG Maker games. · GitHub

## 资料卡片

- 原始网址：https://github.com/RPG-Maker-Translation-Tools/rpgmtranslate-qt
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:02.189603+00:00
- 内容校验：cface686cc19018807da0d93e688b99faf0e974cfd202a8a4d0ab44d82a5bdcb

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/engine-routes/supplemental/rpg-maker-xp-vx-ace.md](../engine-routes/supplemental/rpg-maker-xp-vx-ace.md)
- [references/sources.md](../sources.md)

## 提取内容

Latest commit
History
111 Commits
.github
cmake
docs
examples
icons
licenses
resources
rust
screenshots
scripts
src
translations
.clang-format
.clang-format-ignore
.clang-tidy
.clang-tidy-ignore
.dockerignore
.gitattributes
.gitignore
AGENTS.md
CHANGELOG-ru.md
CHANGELOG.md
CHANGELOG.old.md
CMakeLists.txt
Dockerfile
LICENSE.md
README-ru.md
README.md
README.zh-CN.md
configure.lua
lua
lua.exe
prepare-headers.lua
prepare-release.lua
rpgmtranslate.desktop
rpgmtranslate.manifest.in
rpgmtranslate-qt
README на русском
简体中文
A complete rewrite of the original RPGMTranslate application in C++23/Qt6.
Features
Cross-platform, portable, fast and powerful.
Exceptional performance, powered by low-level Rust/C++ code.
Support for RPG Maker 2000/2003/XP/VX/VXAce/MV/MZ, with automated archive decryption and file parsing.
Easy plain text format that's manually editable.
Translations can be exported into other formats - XLSX, CSV, XML, YAML and JSON.
Built-in CAT features for more than 35 languages.
Convenience-oriented user experience with bookmarks, shortcuts, and highly customizable features.
Batch processing of files using an advanced scripting system: you can even spawn external processes!
Integrated asset inspector, which allows to inspect images, videos, fonts, scripts and more.
Integrated spell-checking and advanced linting, including linting of tags from different plugins (like Yanfly Message Core) and information about them.
partially Integrated Git client.
i guess LanguageTool integration.
Feature requests: Almost anything is possible in Rust and C++. Request features that you and others would benefit from, and we will implement them.
Under the hood, this application uses:
rvpacker-txt-rs-lib to parse text from RPG Maker files and apply the translation.
marshal-rs to parse RPG Maker XP/VX/VX Ace files to JSON.
rpgm-archive-decrypter-lib to decrypt .rgss RPG Maker XP/VX/VX Ace archives.
rpgm-asset-decrypter-lib to decrypt MV/MZ assets.
rm2k-lib to decrypt/encrypt RPG Maker 2000/2003 files.
Using these tools, the program parses the text to .txt files, allows you to edit them, and then write them back to the original form with translation applied.
Stuck? Check the Help > Usage Documentation top menu option.
Releases
Builds are published in the Releases page.
Windows releases require Windows 10 or 11. They are linked statically, so there is nothing to install alongside them.
Every release needs a CPU with x86-64-v3 support: Intel from Haswell (2013) onwards, AMD from Excavator (2015) onwards. Older hardware has to build from source with a lower -march.
Executables are compressed with: upx --best --lzma --brute --ultra-brute --compress-exports=0.
On Linux you will need these dependencies to run the application.
Documentation
Full documentation lives at https://RPG-Maker-Translation-Tools.github.io/rpgmtranslate-qt/.
Installation
See the installation documentation.
Development
See the development documentation.
Support
Me, the maintainer of this project, is a poor college student from Eastern Europe.
If you could, please consider supporting us through:
Boosty (has lower fees)
Ko-fi
We will keep working on the project either way.
License
Licensed under WTFPL.
The repository contains third-party software, that is licensed under other conditions:
icons - Google Material Symbols, Apache License v2.0.
src/3rdparty - contains 3rd-party libraries:
fast_float, MIT
enchantum, MIT
zmij, MIT
miniaudio, Unlicense
TinySoundFont, MIT (tml.h: Zlib)
About
The fastest and lightest GUI for editing and translating RPG Maker games.
rpg-maker-translation-tools.github.io/rpgmtranslate-qt/
Topics
catguiqtqt-apprpg-maker-2000rpg-maker-2003rpg-maker-mvrpg-maker-mzrpg-maker-vxrpg-maker-vx-acerpg-maker-xprusttranslation-tool
Resources
Readme
WTFPL license
Activity
Custom properties
Stars
31 stars
Watchers
3 watching
Forks
5 forks
Report repository
Releases
Sponsor this project
Contributors
Languages

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

