# GitHub - xmoezzz/SiglusExtract: SiglusExtract : A tool that can extract almost all resources used by SiglusEngine and repack some of them for translation. · GitHub

## 资料卡片

- 原始网址：https://github.com/xmoezzz/SiglusExtract
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:44.672289+00:00
- 内容校验：b3c70335a5ef0ab6d02f43d40951f6ecca6efdfaa98e324b56fddbc36448a8b5

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/sources.md](../sources.md)

## 提取内容

Latest commit
History
61 Commits
.github/workflows
images
source
tools
.gitignore
.gitmodules
README.md
SiglusExtract
SiglusExtract : A tool that can extract almost all resources used by SiglusEngine and repack some of them for translation.
Related Projects
siglus_rs: A Rust reimplementation of SiglusEngine, for cross-platform purposes.
siglus_static_key_tool: A Rust command-line tool for static SiglusEngine second-layer key recovery.
Key File
SiglusEngine uses a two-layer key system to protect its resources. The second-layer key is different for each game, which is required for decryption and repacking.
Now SiglusExtract can automatically dump key.toml to the game directory, which can be recognized by siglus_rs project for running a game.
OpenSource License
All source code files are licensed under GNU General Public License v3 (GPLv3).
Note
SiglusExtract has stopped developing, no new feature in the future.
Bug Report
Clone this repo & Pull Request
New tools
omvdecoder: ⚠️⚠️⚠️support both 24bit and 32bit video -> https://github.com/xmoezzz/omvdecoder
How to build
VS2013 (or higher)
WDK (Windows7, Windows8, Windows 8.1)
CMake
How to use
SiglusExtract works in more or less the same way as KrkrExtract.
First, copy the two files above, SiglusExtract.exe and SiglusExtract.dll, into game directory.
(Please note: if you have applied to the game an older version of AlphaROMdiE, which modifies game files, the modification could cause a conflict. Please restore the original executable before using SiglusExtract. If you have used a newer version of AlphaROMdiE, such as the latest Build 20140214, you should be fine.)
Once both files are in game directory, double-click on SiglusExtract.exe or drag game executable onto SiglusExtract.exe to launch.
If no error occurs and you are greeted with the window shown above, then congratulations, you have successfully launched SiglusExtract.
Drag various game resource files onto this window to start unpacking.
You may drag single / multiple files or folders at once.
Supported resource types
Images: *.g00, *.g01
Videos: *.omv
Audio: *.nwa, *.owp
Archives: *.ovk, *.nwk
Script: Scene.pck (file must be in this exact name)
Config: Gameexe.dat (file must be in this exact name)
Features
G00 Image:
(1) bmp: extract as BMP image file;
(2) png: extract as PNG image file;
(3) jpg: extract as JPEG image file.
NWA Audio:
(1) wav: extract as WAV audio file;
(2) flac: extract as FLAC audio file;
(3) vorbis: extract as Vorbis-encoded Ogg container audio file.
OWP:
(1) Decryption: decrypt into Ogg file;
(2) Raw: copy without decrypting.
OMV Movie:
(1) normal ogv: extract as regular Ogv video file, which can be played by most video players;
(2) png sequence: extract as a PNG sequence. If the original OMV video contains an alpha channel, this option will help you correctly extract it.
Extract Text:
(1) No Encryption: file has no additional encryption;
(2) Has Encryption: file has additional encryption.
(SiglusExtract can detect whether additional encryption exists, so manually changing this setting isn’t necessary.)
Repack Scene.pck:
Specify a directory containing all .ss script files for the currently loaded game. You may also specify output file name.
Click on “Do Pack!” to start packing.
Repack Gameexe.dat
Similarly, specify decrypted Gameexe.txt (must be encoded with UTF16-LE w/ BOM).
Universal Patch
Inherit Icon: Inherit icon used by game. Patched game executable will use this icon.
Click on “Make Universal Patch” to create patch.
Notice: (Incompatible with old version)
Now Universal Patch will do almost everything for you, including:
Bypass SiglusEngine's DVD check
Bypass Japanese font check(BUT : pls choose monospaced font)
Bypass Font distance check
ini config is deprecated!!! use SiglusCfg.json instead.
List of Specialized Tools
Omv2Avi.exe
There are two types of OMV video files, 24-bit and 32-bit. 32-bit OMV files incorporate a specially-encoded alpha channel (to record transparency), and thus cannot be correctly played by most video players and editors. Omv2Avi, when fed with a 32-bit OMV file, will convert it into an uncompressed 32-bit AVI video file (with transparency data preserved), which can be easily edited in most video editing softwares. (If you feed a 24-bit OMV file instead, Omv2Avi will convert it into a standard Ogv video file, just as SiglusExtract would.)
Please note: uncompressed AVI video files take up colossal amounts of disk space. Before you convert, please ensure that 1) the file system on your hard drive supports single files larger than 4 gigabytes; and that 2) you have lots of free disk space.
vaconv
vanconv is a component of RLdev, a RealLive (predecessor to SiglusEngine) resource extracting and repacking tool developed by Haeleth. You can use vaconv if your translation project requires you to edit game images and pack them back into g00 format. For a detailed guide on how to use vaconv, run it in command prompt without parameters.
G00packMax.exe (located inside g00Pack_official folder)
G00packMax is an official tool developed by Visual Art’s itself, capable of packing BMP and PSD images into g00 files. In some situations, vaconv may fail to properly repack; when this happens, please use G00packMax instead.
For example, when one g00 file contains multiple images whose coordinates overlap, vaconv will only be able to pack the last image of the series into g00, because it overwrites the previous image each time a new image is added.
Instead, pack the series of images, in its correct order, into one PSD file, and insert an empty (transparent) layer named #CUT as the top layer (see image above for illustration). The last step is to repack this PSD file using G00packMax. For more info on how to use G00packMax, please read the text files under the g00Pack_official folder (in Japanese).
Special thanks
User guide translated by cklodar
About
SiglusExtract : A tool that can extract almost all resources used by SiglusEngine and repack some of them for translation.
Resources
Readme
Activity
Stars
377 stars
Watchers
11 watching
Forks
49 forks
Report repository
Releases
Packages
Used by
Contributors
Languages

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

