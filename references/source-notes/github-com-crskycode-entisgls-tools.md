# GitHub - crskycode/EntisGLS_Tools: EntisGLS engine tools. · GitHub

## 资料卡片

- 原始网址：https://github.com/crskycode/EntisGLS_Tools
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:44.182011+00:00
- 内容校验：7f9c21815725a9ec1814767b14e4ea26e420d0607b68bcf23b909cdaeea9094e

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/sources.md](../sources.md)

## 提取内容

Latest commit
History
65 Commits
.github/workflows
CSXTool
CSXToolPlus
.editorconfig
.gitattributes
.gitignore
EntisGLS_Tools.sln
LICENSE.txt
README.md
CSX Tools
Script translation tool for EntisGLS visual novel engine.
Usage
Extract strings
CSXTool works with 1.x version. In these versions, no conststr section in script, all string literals are written in image section.
To extract strings from script, run command
CSXTool -a Script.csx
or try -e mode:
CSXTool -e Script.csx
Note -e mode only works with a few games, use -a mode instead if it doesn't work.
CSXToolPlus works with 2.x ~ 3.x version. In these versions, all string literals are written in conststr section.
To extract strings from script, run command
CSXToolPlus -a Script.csx
or
CSXToolPlus -a Script.csx -v2
Edit strings
Write your translation in ◆ line.
The ◇ line can be delete.
◇80000000◇こんにちは
◆80000000◆Hello
Import strings
To import edited strings, make sure Script.csx and Script.txt in same folder, run command
CSXTool -b Script.csx
If the strings is extracted by using CSXToolPlus, run command
CSXToolPlus -b Script.csx
or
CSXToolPlus -b Script.csx -v2
You can get the new script that named with Script.new.csx.
Note
This repository does not accept any issues about modifying the engine, please do not submit such issues.
About
EntisGLS engine tools.
Resources
Readme
GPL-3.0 license
Activity
Stars
34 stars
Watchers
3 watching
Forks
1 fork
Report repository
Releases
Used by
Contributors
Languages

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

