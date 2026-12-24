# NScripter / ONScripter translator — .nsa · RuneTranslate

## 资料卡片

- 原始网址：https://runetranslate.com/engines/nscripter
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:04.680148+00:00
- 内容校验：eee4adccebe737109125f4339d845ea5fe374d411b6e73c3a9a3eb57224d3463

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/sources.md](../sources.md)

## 提取内容

NScripter (by Naoki Takahashi) is the closed-source Windows engine a huge slice of Japanese indie and commercial visual novels were authored on; ONScripter is the open-source (GPL) cross-platform runtime — Linux, macOS, Android, ONScripter-EN, Ponscripter — that fan translators actually ship their translated builds on. RuneTranslate covers both. It reads the game's loose script — an nscript.dat or pscript.dat in the engine's standard encoded form, or a plaintext 0.utf / 0.txt — decodes the Shift-JIS / CP932 (or UTF-8) dialogue, lists every translatable line, and on export re-encodes it in the same form the original .dat used, writing a loose script the engine loads over any archive. It automatically applies the one-byte text marker so a translated English line isn't mis-parsed as a command (the classic NScripter trap), and it translates the source-language text (Japanese by default) baked into title screens, menus, and buttons via image-text OCR. Most games ship the script loose (which is fully supported); a script packed only inside an .nsa / .sar archive isn't read yet, and SPB-compressed image art is still being hardened. Exports are confirmed in-game on a real title, Thai included.
Glossary tip for this engine
Visual novels lean on a fixed cast and recurring terminology across thousands of lines, and machine translation will spell a heroine's name three different ways across three chapters. Glossary your characters, place names, and recurring terms up front so every line of dialogue and every menu renders them identically.
Glossary 101
How to translate NScripter / ONScripter
STEP 1
Open the NScripter / ONScripter game folder
Point RuneTranslate at the game directory — the folder with the game's .exe (or an ONScripter binary), the script (nscript.dat, pscript.dat, or a plaintext 0.utf / 0.utf.txt / 0.txt), and the .nsa / .sar archives. Detection keys on those script markers — a bare 0.txt or a lone .nsa on its own isn't enough, it needs a corroborating NScripter signal (the engine font, an ONScripter binary, or a real script file). Your original folder is never modified.
STEP 2
Extract and decode the script
RuneTranslate reads the nscript.dat / pscript.dat (or a plaintext 0.utf / 0.txt), decodes the Shift-JIS / CP932 (or UTF-8) text, and lists every translatable line in the editor grouped by file. Engine markup and command tokens are masked behind numeric placeholders so the provider never mangles them.
STEP 3
Translate via your preferred provider
These games are dialogue-heavy and tone-sensitive, so an LLM (OpenAI GPT-4o / Anthropic Claude) or DeepL usually reads best; free Google Translate or a local model (Ollama / LM Studio) covers short menu strings, and you can point the OpenAI-compatible provider at OpenRouter or NanoGPT. An optional AI-refiner second pass tightens the literal phrasing.
STEP 4
Translate the baked-in image text
Much of the NScripter UI is pre-rendered art, so the Japanese on title screens and buttons is pixels, not strings. Box each piece of text on an image, recognize it, translate it, and on export the translated image is written loose into the export so the engine loads it over the .nsa archive.
STEP 5
Export a translated build
On export, RuneTranslate copies the game and writes the translated script back as a loose file — re-encoded to Shift-JIS / CP932 in the same .dat form the original used, with the one-byte text marker applied — plus any translated images loose alongside it. Run the exported copy on NScripter or ONScripter and it plays in your language.
Supports
nscript.dat / pscript.dat read and write-back, and plaintext 0.utf / 0.utf.txt / 0.txt scripts
Shift-JIS / CP932 round-trip (and UTF-8 on modern ONScripter-EN / Ponscripter builds)
The one-byte text marker auto-applied so English lines are not mis-parsed as commands
Baked-in image text on titles / menus / buttons via image-text OCR
Dialogue + UI strings (choices, captions) listed and grouped in the editor
Output is a full, runnable translated copy — loose files the engine loads over the archives
Limitations
Confirmed in-game on a real title; still check your exported game before you share it
A script packed only inside an .nsa / .sar archive (no loose nscript.dat / 0.txt) is not extracted yet
Scripts in a custom, non-standard format may not open
SPB-compressed and heavily stylised image art may need a manual touch-up
On legacy Shift-JIS scripts, Thai ships with its own font; other non-Latin targets are limited by what the game fonts can render
Related reading
The full NScripter / ONScripter translation walkthroughRead the guide ›
Related reading
RuneTranslate vs TextractorRead the guide ›
Documentation
Your first translationRead the guide ›Export a translated gameRead the guide ›
Other supported engines
GettextRPG MakerRPG Maker XP/VX/AceRen'PyKirikiriWolf RPGTyranoBuilderElectron VNUnityBakinSRPG StudioGodotArtemisYU-RISAliceSoftUnrealLiveMakerGameMaker

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

