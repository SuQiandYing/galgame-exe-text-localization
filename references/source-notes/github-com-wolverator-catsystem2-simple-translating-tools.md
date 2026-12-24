# GitHub - Wolverator/CatSystem2-Simple-Translating-Tools: Single-click tools to "extract movies, images and text right to editable state" and "pack all it back". Or as simple as I am able to make it :D (WIP) · GitHub

## 资料卡片

- 原始网址：https://github.com/Wolverator/CatSystem2-Simple-Translating-Tools
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:44.316559+00:00
- 内容校验：359980cdf0d62f9bcc45a1ae13e71478d8b4de84c529cca716ff5d99f119820a

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/sources.md](../sources.md)

## 提取内容

Latest commit
History
31 Commits
tools
1) unpack.bat
2) apply names translations.bat
3) pack.bat
Readme.md
search.bat
search.py
searchInExcelTables.bat
searchInExcelTables.py
CatSystem2 Simple Translating Tools
Single-click tools to "extract text right into editable state" and "pack all it back". Or as simple as I am able to make it :D (WIP)
In case of troubles you also can contact me (faster) at Discord: sherekhanromeo
Requirements:
Python 3.10+ and its modules:
pip install pandas
pip install xlsxwriter
pip install colorama
pip install openpyxl
Changelog v0.8.1:
Basic stable .cstl files translation support (TODO: automate language-related indexes)
Code fixes
Next goal: rewrite code for multithreading support and make it into UI.
HUGE thanks to Trigger and his TriggersTools.CatSystem2 wiki for gathering all info on CS2 file formats and tools in one place!
How to use:
copy .bat files and tools folder into your game folder
run 1) unpack.bat to get:
source game files will be all extracted game files. They are there for references, if you need them - copy them into other folder and edit them there.
translate here folder with .xlsx (and sometimes also.ini) files that contains all translatable text
translate names in translate here/nametable.xlsx and run 2) apply names translations.bat to apply names translations to all .xslx files in translate here/clean texts/ folder. (made for exact names placing to make sure some in-game features still work)
running 3) pack.bat will generate updateXX.in archive with files included:
all translations from translate here/clean localization texts/ .ini files will be automatically converted into .cstl game scenes scripts
all translations from translate here/clean texts/ .xlsx files will be automatically converted into .cst game scenes scripts
all files from subfolders in translate here/your files AS IS folder (do NOT place files directly in your files AS IS - they will be ignored! Use your files AS IS/other folder for that)
IF GAME HAS LOCALIZATION .cstl/.ini FILES, THEY ARE PRIOR OVER .cst/.xslx TRANSLATION FILES.
IN THIS CASE TRANSLATE USING ONLY .cstl/.ini FILES. (unless you know what you're doing :D)
Unpacker features:
extracts:
.int archives (using exkifint_v3.exe by asmodean)
.cst into .txt (using cs2_decompile.exe by Trigger)
.cstl into .ini (using cstl_tool.zip by Trigger)
also extracts everything worth translating into .xlsx files inside according folder
places files in according folders:
source game files folder with original game files used later as reference
folder texts with .txt files (already unpacked from .cst files)
folder for manual processing with other files:
folder animations with .anm files
folder images with .hg2 and .hg3 files
folder movies with .mpg files
folder scripts with .fes and .kcs files
folder sounds with .ogg and .wav files
translate here folder with everything ready to be translated or packed:
folder clean texts with .xslx files containing main game texts (extracted from text .txt files, will be used by this tool to generate new scene-files for your game)
folder clean localization texts with .ini files containing main game localizations
folder your files AS IS with categories (files you add there will be packed into archive, but won't be changed by this tool)
Packer features:
copies original game files from source game files/texts folder and nametable.csv, applies translations to them and packs translated files
takes all files in translate here/your files AS IS subfolders and packs them "as is"
Tested on games:
Amakano+ (non-steam, unrated) = ✅ success
Grisaia no Kajitsu (non-steam, unrated) and (steam, all-ages) = ✅ success
Grisaia no Meikyuu (non-steam, unrated) = ✅ success
Grisaia no Rakuen (non-steam, unrated) = ✅ success
NekoPara vol.3 (non-steam, unrated) = ✅ success
The girl who's called the world (non-steam, unrated) = ✅ success
Yuki Koi Melt (non-steam, unrated) = ✅ success
Known problems:
ShiftJIS (game engine encoding) doesn't support use of some specific symbols from some languages:
Ää, Öö, Üü, ß from German;
Áá, Ââ, Ãã, Àà, Çç, Éé, Êê, Íí, Óó, Ôô, Õõ, Úú from portuguese;
Ññ from Spanish;
Èè, Ëë, Îî, Ïï, Ûû, Ùù, Ÿÿ from French; etc.
Possible solution = create and use custom font that shows required unsupported symbols instead of unused symbols (f.e. Cyrillic ones),
E.g.: you need the game to show word Färbung so you type something like Fьrbung and font shows ь as ä. Added it into ToDo list, will try to solve later.
About
Single-click tools to "extract movies, images and text right to editable state" and "pack all it back". Or as simple as I am able to make it :D (WIP)
Resources
Readme
Activity
Stars
34 stars
Watchers
1 watching
Forks
3 forks
Report repository
Releases
Packages
Contributors
Languages

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

