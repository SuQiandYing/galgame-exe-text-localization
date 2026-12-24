# GitHub - kokseen1/FelineSystem2: An open source remake of the CatSystem2 visual novel engine. · GitHub

## 资料卡片

- 原始网址：https://github.com/kokseen1/FelineSystem2
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T07:05:52.187398+00:00
- 内容校验：753f73f30ef084a928233d53232dd69fea65da050c22e72eadd019d90ea4f4be

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/catsystem2-utf8-transplant.md](../implementation-notes/catsystem2-utf8-transplant.md)
- [references/sources.md](../sources.md)

## 提取内容

Latest commit
History
368 Commits
build/apps/assets
include
src
.gitattributes
Makefile
README.md
FelineSystem2
An open source remake of the CatSystem2 visual novel engine.
A makeshift demo of the current version can be found here.
Controls
Click/Scroll - Advance text
Ctrl/Enter - Advance text, hold to skip
SPACE - Hide message window
f - Toggle fullscreen
1-9 - Select choice
Shift + Alt + 1-9 - Quick save to slot 1-9
Shift + 1-9 - Quick load from slot 1-9
Features
Multi-platform (WASM, Windows SDL2)
Raw KIF archive decryption
HG-3 image decoding and caching
Custom-built CatScene recursive-descent parser
KIF Database Structure
FelineSystem2 implements a custom database of the game's KIF archives and assets, stored as a binary file.
Archive Table
Data Type
Value
Description
char[len]
ArchiveName
NULL-terminated filename of the KIF archive
uint32
EntryCount
Number of entries in archive
unsigned char
IsEncrypted
0x01 if archive is encrypted, 0x00 otherwise
byte[4]
FileKey
Blowfish key for decrypting entries (Only exists if IsEncrypted is 0x01)
0x00
TableEnd
Signifies end of table
Archive Item Entry
Data Type
Value
Description
char[len]
FileName
NULL-terminated deobfuscated filename
uint32
Offset
The offset to the entry's data
uint32
Length
The length of the entry's data
Notes
Parser
If statements must contain a whitespace after the closing parenthesis of the condition
if (#300==0) #(950+#300)=512
Operators follow C-Style left-to-right precedence and associativity
Integers and strings are the only data types that exist
#300=0
str 50 bg02
Variable names can only be integers
Variable names can be dynamically evaluated
#(950+#300)=512
Script
blend argument specifies the alpha value that the image will be displayed at
cg 0 blend 255 will display a completely opaque CG while cg 0 blend 0 will display a completely transparent CG
rdraw command after an image specifies the duration to fade to the target opacity
rdraw 30 will take 30 frames to fade the image from alpha 0 to the target alpha (e.g. 255 by default)
Units are likely in frames at 60fps (0.0167s/frame) regardless of the game's refresh rate setting
An rdraw command will apply to all images within a script block (from a user input to the next wait command)
wait command without arguments will block until any time-based command completes
wait after a rdraw 30 command will wait for the 30 frames taken to completely fade in the images before proceeding to the next command
wait with arguments behaves differently from standalone wait
wait 60 will block for 60 frames before proceeding to the next command
wait 60 will not be aware of any time-based commands like rdraw and will not block until rdraw completes
wait is sometimes used along with wait 60 consecutively
cg 0 attr 1 (70+0) (80+0)
cg 0 attr 2 (75+0) (85+0)
Assigns the BaseX, BaseY values of the specified image cg 0 to the variables #(75+0) and #(85+0) respectively
Special Thanks
Trigger for creating such an amazingly comprehensive knowledgebase of the CS2 engine
asmodean for being a pioneer in reversing the CS2 engine
Dodder for Hacking the Grisaia for localization
koestl for his impeccable translations and contributions to localization
About
An open source remake of the CatSystem2 visual novel engine.
Topics
adventure-game-enginecc-plus-pluscatsystemcatsystem2emscriptengalgamegrisaiareverse-engineeringsdl2visual-novelvisual-novel-enginevisual-novel-frameworkwasmwebassembly
Resources
Readme
Activity
Stars
41 stars
Watchers
3 watching
Forks
6 forks
Report repository
Releases
Packages
Contributors
Languages

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

