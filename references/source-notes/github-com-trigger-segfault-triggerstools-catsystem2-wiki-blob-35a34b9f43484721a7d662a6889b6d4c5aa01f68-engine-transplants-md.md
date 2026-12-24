# Engine Transplants · trigger-segfault/TriggersTools.CatSystem2 Wiki · GitHub

## 资料卡片

- 原始网址：https://github.com/trigger-segfault/TriggersTools.CatSystem2.wiki/blob/35a34b9f43484721a7d662a6889b6d4c5aa01f68/Engine-Transplants.md
- 实际读取地址：https://github.com/trigger-segfault/TriggersTools.CatSystem2/wiki/Engine-Transplants
- 来源类型：github-wiki-fallback
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:31.898262+00:00
- 内容校验：85379329f58dd1eb2068ae4b9bf1454147f34e569ce2287d0d26cf5fa18a8f6a

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/catsystem2-utf8-transplant.md](../implementation-notes/catsystem2-utf8-transplant.md)

## 提取内容

Engine Transplants
Transplanting an engine is the process of changing, upgrading, or swapping the internal 'functions' (or 'body') of a CatSystem2 visual novel, while still retaining the game 'content' (or 'personality'). Similar to porting to another engine/platform, but realistically a 1-man job, requiring very few changes to game files.
This also has the benefit of being less of a legal 'gray area' for copyright, as diff patches would not be adding game content from other sources/versions (besides that of the target engine).
🚧 This page is a work in progress
Goals of Transplanting
Localization / UTF-8 support
System Compatibility
Remove DRM
List of Procedures
Case 1: Grisaia no Kajitsu => Nekopara Vol.3
Method: Replace the engine of Grisaia no Kajitsu with a version of CatSystem2 supporting CSTL Localization and UTF-8 features.
Materials:
Grisaia no Kajitsu (EN, 18+) - denpasoft
Nekopara Vol.3 (EN, 18+) - denpasoft(?)
MakeInt.exe - cs2 toolset v4.01
exkifint (any int extractor)
Resource Hacker
Procedure:
Step 1: TODO
Desired Result: Add CSTL Localization support and improve ver community localization efforts
Status: FAILURE - eventual followup with alternative engine
Writeup: Character sprite drawing throws errors, and never succeeds. Possibly related to use of E-Mote! in Nekopara Vol.3, which seems to cause awkward behavior with classic character sprite drawing.
Case 2: Happiness! Emotion => Djibril 4 Trial
Method: Replace Happiness! Emotion with similar engine version to remove DRM (of which required external software)
Materials:
Happiness! Emotion (JP, 18+) - fanza games
Djibril 4 Trial v1 (JP, 18+?) - trial mirror site
MakeInt.exe - cs2 toolset v4.01
exkifint (any int extractor)
Resource Hacker
WinRAR (any extractor supporting installers)
Python 3 Interactive Shell
Procedure:
Step 0: Extract Happiness! Emotion game data from installer using WinRAR, bypassing any possible installation attempts or DRM walls
Step 1: Extract real cs2.exe from Hapiness! Emotion cs2.exe (which was named SdWrap in the resources).
The real exe was at file offset 0x1c000, and went until the end of the file. There was 0x10000 of garbage data between SdWrap and Cs2, it's unknown if this is a fixed length, but Cs2 can reliably be detected by searching for a standard PE executable header past offset 0 (really past the end of the SdWrap exe, which can be determined by the final section offset and length)
This was all done via Python 3's Interactive Shell, Resource Hacker was used during resource inspection.
Step 2: Extract KEY_CODE, V_CODE, V_CODE2 from Happiness! Emotion Cs2 resources
Although V_CODE (1) could easily be found without, and KEY_CODE can be whatever you want, V_CODE2 must be obtained from the game executable.
V_CODE2 is needed to extract resources from Happiness! Emotion int archives
Step 3: Replace KEY_CODE, V_CODE, V_CODE2 in Djibril 4 Trial Cs2
Simply done by exporting the raw binary data of all 3 resources, and replacing them with Resource Hacker (decryption is unnecessary)
Step 4: Replace emotedriver.dll
The single revision version change between engines 2.6.1.67 => 2.6.1.68 and difference in emotedriver.dll libraries, was enough to cause crashing the moment the E-Mote logo was to play on the title intro slides. (It's possible this too had the SdWrap DRM, but it was never checked.)
Step 5: TODO
Status: SUCCESS - game runs correctly, no noticeable issues
Writeup: TODO
Case 3: Grisaia no Kajitsu UTF8 transplant
Method: Replace the engine of Grisaia no Kajitsu with a version of CatSystem2 supporting CSTL Localization and UTF-8 features. (2nd attempt)
Materials:
Grisaia no Kajitsu (EN, 18+) - denpasoft
Happiness 2! Sakura Celebration (JP, 18+?) - unknown source
Nekopara Vol.3 (EN, 18+) - denpasoft(?)
MakeInt.exe - cs2 toolset v4.01
exkifint (any int extractor)
Resource Hacker
jpcmd (+LocaleEmulator) enable Japanese command prompt for compiling FES files with fes.exe (also for mc.exe, although it was not required)
cs2_tool / cs2_decompile - personal tools for extracting/decompiling scripts and int archives. Script decompilation is necessary for FES, but only requires Zlib to read the file and extract the full raw text.
catsys Python3 personal library, used for CSTL file generation, and scanning of the initial EN message sets.
Procedure:
See the full page detailing the entire procedure
Status: SUCCESS - procedure requires modification of game files that may not be predictable with automation or guides alone. Developer/programmer/expert on Cs2 may be required on a team to add the initial UTF-8 support. (FES scripts are terrifying beasts)
Writeup: TODO
General Info
File Formats
KIF Archive
HG‐2 Image
HG‐3 Image
ANM Animation
CST Scene
CSTL Localization
FES Screen
ZT Package
Key Files
Encryption Methods
Blowfish cipher
Beaufort cipher
CRC-32
Mersenne Twister
V_CODEs
Decompiling
Localization
Debug Mode
Shift JIS
Clone this wiki locally

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

