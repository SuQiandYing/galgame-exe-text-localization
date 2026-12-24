# GitHub - ShadowGiraffe1333/qlie-pack-tools at d70f14bf4974e62f2d1131eab568f8e0c0eeecb8 · GitHub

## 资料卡片

- 原始网址：https://github.com/ShadowGiraffe1333/qlie-pack-tools/tree/d70f14bf4974e62f2d1131eab568f8e0c0eeecb8
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:52.616142+00:00
- 内容校验：85be8f74a94b38f4f02361b606bc2ecf89640eb4e6e23b9f7850ab14e8ba7bae

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/legacy-engine-routing.md](../implementation-notes/legacy-engine-routing.md)
- [references/sources.md](../sources.md)

## 提取内容

Latest commit
History
3 Commits
LICENSE
README.md
dpng2png.py
filepack31.py
FilePack Tools (Python Rewrite)
针对美少女万华镜QLie引擎*.pack文件的解包与打包工具。
Unpacking and packing tools for the *.pack files of the Bishoujo Mangekyou QLie engine.
『美少女万華鏡』（QLieエンジン）の *.pack ファイルを展開・作成するためのツール。
This project is a complete Python rewrite based on the original C/C++ tools from hz86/filepack.
Overview
The primary goal of this repository is educational clarity. Many performance-oriented C/C++ optimizations present in the original codebase were intentionally removed in favor of clean, readable, and straightforward Python code.
By prioritizing transparent logic over raw execution speed, this codebase serves as an accessible reference for understanding the underlying package structure and custom DPNG image format.
Usage
1. FilePack Unpacker / Packer
Extract contents from .pack archive files:
python3 filepack31.py unpack <in.pack> <out_dir>
Running the script without parameters prints the command reference:
Bishoujo Mangekyou [FilePackVer3.1] unpack tool (Python)
usage: python3 filepack31.py unpack <in.pack> <out_dir>
2. DPNG to PNG Converter
Convert specialized DPNG image assets into standard PNG format. You can process an individual file or recursively convert an entire directory tree in place:
# Convert a single file
python3 dpng2png.py -f <in.png> <out.png>
# Recursively convert all *.png files in a directory
python3 dpng2png.py -a <dir>
Executing the script without options displays basic usage info:
Bishoujo Mangekyou [DPNG -> PNG] tool (Python)
usage:
python3 dpng2png.py -f <in.png> <out.png> convert one file
python3 dpng2png.py -a <dir> recursively convert *.png in place
Credits & References
Original C/C++ toolset and reverse engineering work: hz86/filepack
All game assets and file formats belong to their respective original developers.
About
Tools for unpacking and repacking game assets from the Bishoujo Mangekyou series (which uses the QLie engine), and a tool for converting the `.dpng` files within those assets to `.png` format.
Resources
Readme
License
Activity
Stars
0 stars
Watchers
0 watching
Forks
0 forks
Report repository
Releases
Packages
Contributors
Languages

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

