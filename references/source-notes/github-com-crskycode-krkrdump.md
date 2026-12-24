# GitHub - crskycode/KrkrDump: Extract files from Kirikiri Z engine. · GitHub

## 资料卡片

- 原始网址：https://github.com/crskycode/KrkrDump
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:33.721786+00:00
- 内容校验：3ddd9812cfce360488350e21dafe8a41048653b18984c971a759995d0477f9c0

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/sources.md](../sources.md)

## 提取内容

Latest commit
History
13 Commits
.github/workflows
Common
Detours @ 66d6f2d
KrkrDump
KrkrDumpLoader
KrkrPlugin
cJSON @ a6424b8
zlib @ cacf7f1
.gitattributes
.gitignore
.gitmodules
KrkrDump.sln
LICENSE.txt
README.md
Kirikiri Z File Dumper
This tool is designed to work with newer versions of the Kirikiri engine, enabling file extraction and analysis.
Usage Instructions
The tool requires a JSON configuration file that must share the same base name as the DLL (e.g., KrkrDump.dll and KrkrDump.json).
Configuration Example
{
"loglevel": 1,
"enableExtract": true,
"outputDirectory": "E:\\games\\game\\dump",
"rules": [
"file://\\./.+?\\.xp3>(.+?\\..+$)",
"archive://./(.+)",
"arc://./(.+)",
"bres://./(.+)"
],
"includeExtensions": [],
"excludeExtensions": [
".ogg"
],
"decryptSimpleCrypt": true
}
Configuration Parameters
loglevel: Controls diagnostic output verbosity:
0: No output
1: Standard logging
2: Detailed logging
enableExtract: Enables file extraction when set to true.
outputDirectory: Specifies the target directory for extracted files (use absolute paths).
rules: Array of regular expressions for file filtering. Modify according to your requirements.
includeExtensions/excludeExtensions: Filters files by extension (mutually exclusive). Empty arrays indicate no filtering.
decryptSimpleCrypt: When enabled (true), attempts to decrypt text files protected with SimpleCrypt encryption.
Installation and Execution
Prepare the configuration file as shown above.
Place the following files in the same directory:
KrkrDump.dll
KrkrDump.json
KrkrDumpLoader.exe
Launch the tool by dragging the game executable (Game.exe) onto KrkrDumpLoader.exe.
About
Extract files from Kirikiri Z engine.
Resources
Readme
GPL-3.0 license
Activity
Stars
320 stars
Watchers
5 watching
Forks
17 forks
Report repository
Releases
Used by
Contributors
Languages

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

