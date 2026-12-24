# LiveMaker translator — LiveNovel .lsb files · RuneTranslate

## 资料卡片

- 原始网址：https://runetranslate.com/engines/livemaker
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:04.825281+00:00
- 内容校验：27e74d071d0ca143a873e6e799ba59aa4441dc63e2d62aa528f9adde8faa327f

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/sources.md](../sources.md)

## 提取内容

LiveMaker (its visual-novel authoring mode is called LiveNovel) is a long-running Japanese engine behind hundreds of indie and commercial VNs. It ships a game as a single Windows .exe with all of its assets packed into a VFF archive appended to the end of the executable — and the script itself compiled into binary .lsb scenario files, so the original plain text is gone. RuneTranslate reads it anyway. It detects a LiveMaker game from the archive's signature, then drives pylivemaker — the reference open-source LiveMaker toolkit — as a bundled sidecar to read every .lsb, pull out the dialogue text blocks and menu choices, and hand them back as a clean list. You translate with any provider — DeepL, an LLM (OpenAI / Anthropic), free Google Translate, or a local model — with the engine's inline formatting tags masked behind placeholders so they can't be mangled, and an optional AI-refiner second pass to tighten phrasing. On export, RuneTranslate re-inserts your translations into the .lsb scenarios and repacks the whole archive back into a copy of the game .exe — a full, runnable translated build you can play directly. It was verified end-to-end on a real 411 MB commercial LiveMaker game: 7,715 dialogue and menu lines extracted, translated, and repacked in seconds, with the rebuilt game intact. The scenario text, menu choices and on-screen captions are covered, and a translated build has been played on a real LiveMaker 2 game; verify your own build in-game before sharing. Source language is Japanese by default and configurable per project.
Glossary tip for this engine
LiveMaker scripts reuse character names and recurring terms across thousands of lines. Add them to your glossary first so every line of dialogue and every menu renders them the same way.
Glossary 101
How to translate LiveMaker / LiveNovel
STEP 1
Open the LiveMaker game folder
Point RuneTranslate at the game directory — the folder containing the LiveMaker .exe (often alongside a live.dll runtime). Engine detection recognises the game's embedded VFF archive automatically; your original files are never modified.
STEP 2
Extract the scenario text
RuneTranslate opens the archive appended to the .exe and reads every compiled .lsb scenario with the bundled pylivemaker sidecar, listing all the dialogue text blocks, menu choices and on-screen captions, with speaker labels for context and the engine's inline tags masked behind placeholders.
STEP 3
Translate the dialogue + menus
Translate with DeepL, an LLM (OpenAI / Anthropic), free Google Translate, or a local model. The inline formatting is frozen so a provider can't reorder or delete it, and an optional AI-refiner second pass tightens the phrasing. Translation memory reuses repeated lines.
STEP 4
Export a runnable translated copy
On export, RuneTranslate re-inserts your translations into the .lsb scenarios and repacks the whole archive back into a copy of the game — a complete, playable build. On LiveMaker 3 it also switches Latin text to half-width so English reads cleanly.
STEP 5
Play + verify
Launch the exported .exe and play. Because it's a full rebuilt copy, there are no loose files to manage. Confirm the dialogue and menus read correctly in-game before sharing.
Supports
The VFF archive embedded in the .exe (or a loose .dat), detected by its signature in pure Rust
Compiled .lsb scenario dialogue text blocks, text selection menu choices and on-screen UI captions, via the bundled pylivemaker sidecar
Full archive repack into a runnable translated copy of the game — verified on a real 411 MB title (7,715 lines)
Inline LiveNovel formatting tags masked behind placeholders so providers can't mangle them
Half-width Latin text on LiveMaker 3 so English / western text renders cleanly
Japanese or English (and other) source scripts — the write-back is language-agnostic
Limitations
Confirmed in-game on a real LiveMaker 2 game; verify your own translated build before you rely on it
Text is stored in the game's Japanese (Shift-JIS) charset — characters it can't represent are flagged, and non-Latin target languages depend on the game shipping a capable font
LiveMaker 2 has no half-width-Latin fix (LiveMaker 3 does), so western text may render full-width
Image / LPM selection menus and text baked into pictures aren't covered by scenario extraction
Split (.dat + .ext) archives export too; the whole archive is rebuilt, so they take longer than the common exe-embedded form
Related reading
RuneTranslate vs Sugoi ToolkitRead the guide ›
Documentation
Your first translationRead the guide ›Export a translated gameRead the guide ›
Other supported engines
GettextRPG MakerRPG Maker XP/VX/AceRen'PyKirikiriWolf RPGTyranoBuilderElectron VNUnityBakinSRPG StudioNScripterGodotArtemisYU-RISAliceSoftUnrealGameMaker

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

