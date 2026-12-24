# YU-RIS engine translator — .ypf and YSTB · RuneTranslate

## 资料卡片

- 原始网址：https://runetranslate.com/engines/yu-ris
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:04.765251+00:00
- 内容校验：5825b2ca57d9233d91b406e4dc2848445caa835a5a5081360a405442ba57ee70

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/sources.md](../sources.md)

## 提取内容

YU-RIS (by raiL-soft) is a long-running Windows scripting engine behind hundreds of indie and commercial Japanese visual novels. Its resources live in .ypf package archives, and the scenario is compiled into YSTB scripts (the .ybn files inside ysbin.ypf, at internal paths like ysbin/yst00000.ybn). RuneTranslate reads the .ypf packages in pure Rust — no external tools — decompressing entries, then parses the compiled YSTB scripts: it splits the four sections (instructions, argument descriptors, string values, line numbers) and decodes them automatically, with nothing to configure. From there it pulls the Japanese dialogue out of the string table and lists every line in the editor, while leaving the engine's command operands, variable names and asset paths excluded by default so you never translate something the script logic compares against. On export it rebuilds the string table — patching every offset so longer or shorter translations fit — re-encodes it the same way, and writes the translated .ybn loose at its archive path. Because the YU-RIS runtime reads a loose file on disk in preference to the same path packed in a .ypf, the game simply loads your translation — there is no repack. It is confirmed in-game on a real title, but YU-RIS varies by release, so test the exported build before you rely on it.
Glossary tip for this engine
Visual novels lean on a fixed cast and recurring terminology across thousands of lines, and machine translation will spell a heroine's name three different ways across three chapters. Glossary your characters, place names, and recurring terms up front so every line of dialogue renders them identically.
Glossary 101
How to translate YU-RIS
STEP 1
Open the YU-RIS game folder
Point RuneTranslate at the game directory — the folder with the game's yu-ris.exe and its .ypf packages (usually in a pac/ subfolder, with the scripts in ysbin.ypf). If the game's scripts are already unpacked, a loose ysbin/ folder of .ybn scripts is detected too. Engine detection recognises the YU-RIS layout automatically; your original folder is never modified.
STEP 2
Read the .ypf packages and decode the YSTB scripts
RuneTranslate opens the .ypf packages in pure Rust, decompresses the entries, and parses the compiled YSTB scripts inside. It decodes each script automatically, with nothing to configure, reads the Shift-JIS string table, and lists every Japanese line in the editor grouped by script file. Engine command operands, variable names and asset paths are surfaced but excluded by default so the story logic stays intact.
STEP 3
Translate via your preferred provider
These games are dialogue-heavy and tone-sensitive, so an LLM (OpenAI GPT-4o / Anthropic Claude) or DeepL usually reads best; free Google Translate or a local model (Ollama / LM Studio) covers short menu strings and choices, and you can point the OpenAI-compatible provider at OpenRouter or NanoGPT. An optional AI-refiner second pass tightens the literal phrasing.
STEP 4
Keep the inline control codes intact
YU-RIS message text threads backslash control codes (newline, colour, ruby) and bracketed tags through the dialogue. RuneTranslate freezes every one of them as numeric placeholders during translation and restores them on the way out, so the translated line keeps the same formatting and pacing as the original.
STEP 5
Export with loose-file override (no repack)
On export, RuneTranslate copies the game and rebuilds each translated YSTB script — patching the string-table offsets so any-length translation fits and re-encoding it the same way — then writes it loose at its original archive path (e.g. ysbin/yst00000.ybn). The YU-RIS runtime prefers a loose file over the same path packed in a .ypf, so the game just reads your translation with no repack. Run the exported copy and it plays in your language.
Supports
Pure-Rust .ypf package reader (with decompression), no external tools or sidecars
Compiled YSTB .ybn scenario scripts parsed in pure Rust (instructions / descriptors / string table / line numbers)
Compiled YSTB scripts decoded automatically, with nothing to configure
Japanese dialogue extracted from the string table; command operands / variable names / asset paths excluded by default
String-table rebuild with full offset patching, so longer or shorter translations fit
Loose-file override export — translated .ybn dropped at its archive path, no repack required
Translate into 30+ languages via DeepL, Google, OpenAI, Anthropic, OpenAI-compatible, or local models
Limitations
Confirmed in-game on a real title, but releases vary, so test the exported build before you rely on it
YU-RIS strings are Shift-JIS (cp932): English and other cp932-representable targets work; non-cp932 scripts (e.g. extended Cyrillic, Korean, Traditional Chinese) need a game-font / encoding workaround that is not yet automated
Text baked into images (title screens, menus, buttons) is not part of the scripts; the image-text OCR flow reaches only images the game keeps as loose files, not ones packed in a .ypf
Per-command message tagging via the YSCM command table is a planned refinement; for now every Japanese string in a scenario script is offered, with non-display strings excluded by heuristic
Related reading
The full YU-RIS translation walkthroughRead the guide ›
Related reading
RuneTranslate vs TextractorRead the guide ›
Documentation
Your first translationRead the guide ›Export a translated gameRead the guide ›
Other supported engines
GettextRPG MakerRPG Maker XP/VX/AceRen'PyKirikiriWolf RPGTyranoBuilderElectron VNUnityBakinSRPG StudioNScripterGodotArtemisAliceSoftUnrealLiveMakerGameMaker

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

