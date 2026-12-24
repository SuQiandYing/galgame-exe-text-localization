# GitHub - AtomCrafty/MajiroTools: A collection of tools for the Majiro Script Engine · GitHub

## 资料卡片

- 原始网址：https://github.com/AtomCrafty/MajiroTools
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:44.203162+00:00
- 内容校验：53e81f7736fd6542d0f67d6caeb022e3617413e2d1fa255409af73ea700ceda6

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/sources.md](../sources.md)

## 提取内容

Latest commit
History
57 Commits
doc
src
.gitmodules
LICENSE
README.md
About MajiroTool
MajiroTool is a tool designed to work with the files used by the "Majiro Script Engine", a visual novel engine. This project was a cooperation with trigger-segfault, who made a lot of very useful discoveries regarding the script format and wrote some tools as well as most of the wiki.
About the "Majiro Script Engine"
We don't know much about the engine's history. It was developed by someone who goes by the name of Koeta Koehata (越畑声太) around 2004.
The earliest known game using the engine is Mahjong by NekoNeko Soft, and even newer versions of the engine still contain a lot of Mahjong specific logic. The theory is that Majiro was developed specifically for that game.
The latest known game is Ryakudatsusha no In'en by Akabei Soft3, though new releases of earlier games have come out since.
The Game Folder
Majiro games are easily identifiable, the game directory usually contains these files:
A single game executable (<name>.exe)
Several .arc archives with the game assets.
A movie folder with any video files the game might use.
A savedata folder with your settings and save data.
Archives
The .arc archives contain the various game files, which include graphics, audio files and scripts. The name can be followed by a number from 1 to 12 if there are multiple archives with the same base name. This is the order the archives are searched in (higher numbers take precedence, so update12.arc has the highest priority):
update.arc
fastdata.arc
scenario.arc
data.arc
slowdata.arc
stream.arc
voice.arc
There must exist at least one update or fastdata archive, as these are the only ones which are searched for the essential file majiro.env at startup. Without this configuration file, the engine fails to boot.
Graphics
Majiro supports images in .bmp, .png and .jpg format, but also defines two proprietary image formats. .rct files contain 24 bit RGB images, while .rc8 files contains 8 bit indexed pixel data. Since .rct files only contain 3 color channels, they are often accompanied by a grayscale .rc8 file, which serves as the alpha channel. For a file <name>.rct the alpha file name has to be <name>_.rc8.
Scripts
Majiro objects (.mjo files) are the binary script files controlling everything the game does.
They are not meant to be read by humans, which is why MajiroTool will disassemble them back into a human readable format.
The source files end in .mjil (Majiro intermediate language) and may be accompanied by an .mjres file of the same name.
These .mjres files use the CSV format and contain all of the text from their corresponding script.
About
A collection of tools for the Majiro Script Engine
Topics
assemblerdisassemblermajiromjotoolkitvisual-novel-engine
Resources
Readme
MIT license
Activity
Stars
46 stars
Watchers
2 watching
Forks
3 forks
Report repository
Releases
Used by
Contributors
Languages

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

