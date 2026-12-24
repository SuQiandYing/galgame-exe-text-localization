# GitHub - arcusmaximus/VNTranslationTools: Tools for translating visual novels · GitHub

## 资料卡片

- 原始网址：https://github.com/arcusmaximus/VNTranslationTools
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:33.488406+00:00
- 内容校验：cb7ffd9101171adf6f0db23484bb201ea1678c223c216d0769b5e9ecb12ca667

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/sources.md](../sources.md)

## 提取内容

This repository was archived by the owner on Jun 2, 2023. It is now read-only.
Latest commit
History
218 Commits
.github/workflows
VNTextPatch.Shared
VNTextPatch
VNTextProxy
external
.gitmodules
LICENSE
README.md
VNTranslationTools.sln
build.bat
VNTextPatch
A tool for extracting original text from, and patching translated text into, a variety of visual novel formats. Currently the following engines are supported:
Engine
Extension(s)
Remarks
AdvHD
.ws2
ArcGameEngine
.bin
Artemis
.asb/.ast/.txt
Append --format=artemistxt to command line for .txt
Buriko General Interpreter/Ethornell
(none)
Append --format=ethornell to command line
CatSystem2
.cst
Cyberworks C,system
.a0
KaGuYa
message.dat
Kirikiri
.ks/.scn/.txt
Append --format=kirikiriks to command line for .txt
Majiro
.mjo
Musica
.sc
Mware
.nut
Propeller/Stuff Script Engine
.msc
RealLive
.txt
Append --format=reallive to command line
Ren'Py
.rpy
ShSystem
.hst
Silky's/AI6WIN
.mes/.map
Qlie
.s
Softpal
script.src
Make sure text.dat and point.dat are available in the same folder
SystemNNN
.nnn/.spt
TmrHiroAdvSystem
.srp/(none)
Append --format=tmrhiroadvsystemtext to command line in case of no extension
Whale
.txt
Append --format=whale to command line
YU-RIS
.ybn
The tool can extract text into Excel workbooks (.xlsx) or JSON files (.json), and reinsert text from Excel, JSON, or Google Docs Spreadsheets. Working with .xlsx files does not require Microsoft Excel to be installed.
The command line syntax is as follows:
Excel:
VNTextPatch extractlocal <folder containing original game files> script.xlsx
VNTextPatch insertlocal <folder containing original game files> script.xlsx <folder to receive patched game files>
JSON:
VNTextPatch extractlocal <folder containing original game files> <folder to receive .json files>
VNTextPatch insertlocal <folder containing original game files> <folder containing .json files> <folder to receive patched game files>
Google Documents:
VNTextPatch insertgdocs <folder containing original game files> <Google Docs spreadsheet identifier> <folder to receive patched game files>
The input folder should only contain the original scenario files. If it contains files of another format, VNTextPatch may not be able to determine the input format to use.
Depending on the game, some customization in the tool's source code may be needed. For example, Kirikiri .ks files have no uniform way of indicating character names in dialogue lines, so you may need to extend KirikiriScript.cs to make the tool aware of the method your specific game uses.
To use insertgdocs, you need either a Google API key or a Google service account. Both can be created and managed on the Google Cloud Dashboard.
If you want to use an API key, open VNTextPatch.exe.config and paste the key in the entry called "GoogleApiKey".
If you want to use a service account, place the account's private key in a file called "google-service-account.json" next to VNTextPatch.exe.
The Google Spreadsheet API needs to be enabled for the API key/service account.
Character name translation
After running extractlocal, VNTextPatch will populate a file called names.xml with all the character names it encountered. If you add translations for these names inside this file and run extractlocal again, the newly extracted spreadsheet will have the translated names prefilled as a convenience.
Word wrapping
Most visual novel engines do not support automatic word wrapping. While it's sometimes possible to change their code to add this support, it's generally easier to "precalculate" the word wrapping by adding explicit line breaks in the patched game files. VNTextPatch can add these line breaks automatically for both monospace fonts (MonospaceWordWrapper.cs) and proportional fonts (ProportionalWordWrapper.cs). Both classes can be configured in VNTextPatch.exe.config. You may need to adapt the tool's source code to make it use the wrapper you want.
Shift JIS extension
Many visual novel engines use Shift JIS (more specifically Microsoft code page 932) to encode text, meaning they can't display characters not supported by this code page. Even in English, though, there are words such as "café" that contain such unsupported characters.
VNTextPatch offers a facility called "SJIS tunneling" for solving this problem. When patching a translation into a game file, it'll detect unsupported characters, replace them by unused SJIS code points (so they'll be accepted by the game), and store the mapping from the unused code point to the original character inside a separate file called "sjis_ext.bin". The proxy DLL (described in the section below) will then read this file, and whenever the game renders text on screen, replace any unused code points by their corresponding original character.
This approach makes it possible to have a large number of otherwise unsupported characters - enough to, say, translate a SJIS game to simplified Chinese. There's no need for the classic approach of shipping a modified font with the glyphs of certain Japanese characters replaced by those of another language.
By default, sjis_ext.bin is created inside the output folder, next to the patched game files. You can pass a fourth argument to insertlocal and insertgdocs to specify an alternative path (which should include the file name). The proxy DLL expects the file to be in the same folder as the game .exe.
VNTextProxy
A proxy d2d1.dll that hooks into the game and helps with making it display non-Japanese text. It can do the following:
Render non-SJIS characters in SJIS-only games (see previous section).
Load a custom font (.ttf/.ttc/.otf) from the game's folder and force the game to use it. The font file name should match the font name.
Reposition rendered characters for correct text display with proportional fonts (as many visual novel engines only do monospace). This currently works for TextOutA() and ID2D1RenderTarget::DrawText().
To a certain degree, make SJIS-only games Unicode compatible. This allows them not only to run on non-Japanese systems without crashing, but also to work with non-SJIS file paths and accept non-SJIS keyboard input (including from IMEs).
If the above is not sufficient for preventing crashes, VNTextProxy can also automatically relaunch the game using Locale Emulator on non-Japanese systems. Users don't need to install the emulator for this; instead, you should bundle LoaderDll.dll and LocaleEmulator.dll with the game.
If the game doesn't reference d2d1.dll, you can use the files from one of the "AlternateProxies" subfolders to turn the DLL into a proxy for, say, version.dll. If the game doesn't reference any of the provided proxies, you can use DLLProxyGenerator to make your own.
Apart from this, chances are you'll need to make some changes to the source code.
In dllmain.cpp, you can uncomment the Locale Emulator relauncher and enable/disable GDI and Direct2D support as needed.
In EnginePatches.cpp, you can add any game-specific hooks you might need. Microsoft's Detours library is already included.
Other VN tools
Depending on your game's engine, you may also be interested in these other tools:
CSystemTools
EthornellTools
KirikiriTools
About
Tools for translating visual novels
Resources
Readme
MIT license
Activity
Stars
425 stars
Watchers
1 watching
Forks
68 forks
Report repository
Releases
Packages
Used by
Contributors
Languages

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

