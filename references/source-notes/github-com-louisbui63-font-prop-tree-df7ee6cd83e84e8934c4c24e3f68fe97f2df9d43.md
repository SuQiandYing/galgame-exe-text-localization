# GitHub - louisbui63/font_prop at df7ee6cd83e84e8934c4c24e3f68fe97f2df9d43 · GitHub

## 资料卡片

- 原始网址：https://github.com/louisbui63/font_prop/tree/df7ee6cd83e84e8934c4c24e3f68fe97f2df9d43
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:45.324800+00:00
- 内容校验：d0eebb677fb3fdc1fcf60ef6c3b597378edabea7783d4495ed204083e9acfb83

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/systemnnn-tools.md](../implementation-notes/systemnnn-tools.md)

## 提取内容

Latest commit
History
12 Commits
include
.clangd
.gitignore
LICENSE
build.sh
cross-clang-mingw.ini
cross-clang-msvc.ini
d2d1.def
dllMain.cpp
font.cpp
font.hpp
font_prop.ini
meson.build
msvc-native.ini
patcher.cpp
patcher.hpp
prop.cpp
prop.hpp
proxy.cpp
proxy.hpp
readme.md
test.py
Font Prop
Font proportionalizer for some System-NNN games that can sometimes be used to replace that of the official English release, especially if it doesn't work on Wine.
Compilation
This project will happily compile on Linux with Clang + MSVC (installed from, e.g. msvc-wine) or Clang + Mingw (from e.g. llvm-mingw).
Cross files are included for reference.
compile with
meson setup build --cross-file your-cross-file.ini
meson compile -C build
Compilation might be possible with mingw32-gcc or the stock MSVC toolchain, but this hasn't been attempted.
Usage
Copy the generated d2d1.dll next to the game's .exe
Copy font_prop.ini next to the game's exe
The font can be changed in font_prop.ini. The default font of the game will be used if you don't specify one
About
Font proportionalizer for SystemNNN games
Resources
Readme
License
Activity
Stars
1 star
Watchers
1 watching
Forks
0 forks
Report repository
Releases
Packages
Contributors
Languages

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

