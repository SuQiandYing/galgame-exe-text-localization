# 检索来源与核验记录

本轮资料检索日期：2026-12-21 至 2026-12-22。先用多组英文/中文查询覆盖 Visual Novel translation/localization tutorial、具体引擎工具与脚本格式、XP3/NSA/ARC/YPF 等封包、字体/字形、Unity/Unreal/Godot/RPG Maker、Windows CP932/GBK/UTF-8 和 Win32 A/W API。随后优先读取官方文档与项目 README；项目页被直接访问并检查 README 的项目范围或当前文档标题。社区网页仅作工具发现和交叉参考，不能替代具体版本测试。

这份来源表不是全部汉化教程或所有引擎的完整目录。公开工具和版本持续变化，搜索引擎结果可能指向过时工具。下载/使用前复核项目发布页、许可、维护状态和输入格式。

## 编码与 Windows 官方参考

- Microsoft Learn，Code Page Identifiers。可查 CP932、936、65001 等代码页 ID。https://learn.microsoft.com/en-us/windows/win32/intl/code-page-identifiers
- Microsoft Learn，MultiByteToWideChar。Windows 多字节编码到 UTF-16 的 API 约定。https://learn.microsoft.com/en-us/windows/win32/api/stringapiset/nf-stringapiset-multibytetowidechar
- Microsoft Learn，Use UTF-8 code pages in Windows apps。关于 UTF-8 代码页的 Windows 应用说明。https://learn.microsoft.com/en-us/windows/apps/design/globalizing/use-utf8-code-page
- Microsoft Learn，TextOutA 和 TextOutW。逐项比较 GDI 的窄字节与 UTF-16 字符计数接口。https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-textouta 和 https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-textoutw
- Microsoft Learn，ExtTextOutA。定位带绘制选项和 clipping rectangle 的 GDI 文本调用。https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-exttextouta
- Microsoft Learn，GetTextExtentPoint32A。检查调用方长度与 GDI 输出像素宽高。https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-gettextextentpoint32a
- Microsoft Learn，GetTextExtentPoint32W。对照宽字符测量接口的缓冲区和字符计数。https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-gettextextentpoint32w
- Microsoft Learn，CharNextA 与 IsDBCSLeadByteEx。检查窄字节字符推进和指定代码页的 DBCS lead-byte 判断。https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-charnexta 和 https://learn.microsoft.com/en-us/windows/win32/api/winnls/nf-winnls-isdbcsleadbyteex
- Microsoft Learn，GetStringTypeA 与 GetStringTypeExW。对照窄字节和宽字符分类路径。https://learn.microsoft.com/en-us/windows/win32/api/winnls/nf-winnls-getstringtypea 和 https://learn.microsoft.com/en-us/windows/win32/api/stringapiset/nf-stringapiset-getstringtypeexw
- Microsoft Learn，IDWriteFactory::CreateTextLayout。确认 DirectWrite layout 的 UTF-16 输入和长度参数。https://learn.microsoft.com/en-us/windows/win32/api/dwrite/nf-dwrite-idwritefactory-createtextlayout
- Microsoft Learn，DrawTextW。检查 API 使用的字符缓冲、显式字符数与字体布局标志。https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-drawtextw
- Microsoft Learn，GetGlyphOutlineA。确认选中字体的 glyph lookup 及宽度返回接口。https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-getglyphoutlinea
- Microsoft Learn，IDWriteTextLayout。查询 DirectWrite 文本 layout 和 hit-testing 接口。https://learn.microsoft.com/en-us/windows/win32/api/dwrite/nn-dwrite-idwritetextlayout

## 官方/上游引擎本地化文档

- Ren'Py Translation。语言目录、翻译生成和脚本本地化流程。https://www.renpy.org/doc/html/translation.html
- TyranoScript 官方 Localization/Translation Feature。https://tyranoscript.com/usage/advance/translate
- Unity Localization Manual。Unity Localization 与翻译表。https://docs.unity.com/en-us/engine/6000.7/manual/localization
- Unity Localization Tables。https://docs.unity.com/en-us/engine/6000.7/manual/localization/translations/tables
- Epic Games，Localization Tools in Unreal Engine。https://dev.epicgames.com/documentation/en-us/unreal-engine/localization-tools-in-unreal-engine
- Epic Games，Localizing Content in Unreal Engine。https://dev.epicgames.com/documentation/en-us/unreal-engine/localizing-content-in-unreal-engine
- Godot 4.4，Localization using gettext。https://docs.godotengine.org/en/4.4/tutorials/i18n/localization_using_gettext.html
- BepInEx Docs。插件框架入口文档，具体游戏与 runtime 兼容性仍要实测。https://docs.bepinex.dev/

## Visual Novel 脚本/资源格式工具

本节项目主要用于格式识别、资源提取/写回或翻译编辑。它们的 README 与源码不能单独证明游戏 EXE 的 decoder、字符长度、测宽或绘制路径，也不计入运行时补丁案例数。针对固定游戏构建的进程内补丁材料另见下方“中文化补丁源码案例”，每个个案仍需核对安装表、调用链与目标版本。

- VNTranslationTools / VNTextPatch README。多引擎格式支持表、JSON/Excel 抽取写回、换行器、SJIS tunneling 与 VNTextProxy 说明。https://github.com/arcusmaximus/VNTranslationTools
- GARbro README。视觉小说资源浏览器及支持格式索引，读取不代表写回。https://github.com/morkt/GARbro
- GARbro Supported Formats。https://morkt.github.io/GARbro/supported.html
- KrkrExtract。README 声明 Kirikiri 2/Z XP3 32/64-bit 提取/重打包并标出停止维护和支持边界。https://github.com/xmoezzz/KrkrExtract
- KrkrDump。Kirikiri Z 资源提取工具项目。https://github.com/crskycode/KrkrDump
- EthornellTools。BGI/Ethornell 工具和两种脚本格式说明。https://github.com/arcusmaximus/EthornellTools
- CatSceneEditor。CatSystem2 CST/CSTL/INT 支持说明和测试边界。https://github.com/marcussacana/CatSceneEditor
- CatSystem2 Simple Translating Tools。另一套社区工具项目。https://github.com/Wolverator/CatSystem2-Simple-Translating-Tools
- FelineSystem2。CatSystem2 的开源重实现，README 记录 KIF 归档解密、资源表和 CatScene 解析器。它用于确认输入层结构，源码本身不等同于商业 CatSystem2 EXE 的 decoder 或绘制路径。https://github.com/kokseen1/FelineSystem2
- KatzeSystem2。CatSystem2 2.6.1.90 的开源重实现，README 记录脚本检查、KCS 调用统计和 C ABI 入口。它用于比较公开实现中的文本对象和运行时接口，目标商业 EXE 仍需独立核对。https://github.com/Alphaly2K/KatzeSystem2
- MajiroTools。Majiro 脚本工具与游戏目录线索。https://github.com/AtomCrafty/MajiroTools
- YuRISTools。YPF、YSER、YSCM、YSTB 工具范围。https://github.com/fengberd/YuRISTools
- MalieKit。FreeMalie/Malie 提取与重打包工具，并标出专属作品工具包。https://github.com/Jannabie/MalieKit
- EntisGLS Tools / CSX Tools。脚本提取模式和版本说明。https://github.com/crskycode/EntisGLS_Tools
- SiglusEngine notes。社区中文项目的 Siglus 汉化工具说明。https://github.com/nakatsusizuru/SiglusEngine
- SiglusExtract。资源提取和部分重打包说明。https://github.com/xmoezzz/SiglusExtract
- Artemis Engine Port Tools。跨平台移植工具集合，平台范围按项目 README 确认。https://github.com/ATSPwang618/artemis-engine-port-tools
- ONScripter-EN。维护分支说明。https://github.com/Galladite27/ONScripter-en
- NScripter API docs。NScripter 与主要 ONScripter 变体文档。https://github.com/insani-org/nscripter-api-doc
- NScripter2 root.lua 固定提交。记录脚本文件读取、basic.utf8_flag、ANSI 到 UTF-8 的入口和 basic.loadscript。https://raw.githubusercontent.com/NaokiTakahashi/NScripter2/855f3576e0a75ee2e8a63a21883944f64611242d/%E3%82%A8%E3%83%B3%E3%82%B8%E3%83%B3%E6%9C%AC%E4%BD%93/root.lua
- NScripter2 system.lua 固定提交。记录 UTF-8 到 UTF-16、ZLEN、逐字符 font.put、Ruby、换行和 backlog。https://raw.githubusercontent.com/NaokiTakahashi/NScripter2/855f3576e0a75ee2e8a63a21883944f64611242d/%E3%82%A8%E3%83%B3%E3%82%B8%E3%83%B3%E6%9C%AC%E4%BD%93/system.lua
- LiveMaker community translation toolkit。工具存在及变更应对照项目页面和具体版本。https://github.com/TTitanUA/liveMaker_translate_tools
- LiveMaker 中文台词汉化教程。该教程记录 UTF-8-SIG CSV、CP932/JIS 映射和替换字体路线。https://github.com/CyanidEEEEE/Livemaker-chinese-tl/blob/a64e4b6259f2424440c2b02645bb6b83ca1f1159/README.md
- codeX RScript 脚本反汇编与重组工具。README 将 .gsc 定位为 Liar-soft/raiL-soft Engine 的场景脚本，并列出已测试作品。https://github.com/TesterTesterov/gscScriptCompAndDecompiler/blob/b9e29c97429838b9b6ca29861e7a50b4a10c370e/README.md
- RaiLTools 固定提交。记录 codeX 的 .gsc、.xfl、.lwg 和 .wcg 读写接口及 CP932 字符串表。https://github.com/EusthEnoptEron/RaiLTools/blob/cad296272c6f46596ba157eeca83da7180e4ea35c/README.md
- RaiLTools GSC 解析源码。固定提交记录大端头字段、字符串声明/定义区和 CP932 NUL 字符串。https://github.com/EusthEnoptEron/RaiLTools/blob/cad296272c6f46596ba157eeca83da7180e4ea35c/RailTools/GscFile.cs
- RaiLTools GSC 命令翻译器。固定提交记录文本命令、跳转、图像上下文和其它 token。https://github.com/EusthEnoptEron/RaiLTools/blob/cad296272c6f46596ba157eeca83da7180e4ea35c/RailTools/RScript/CommandTranslator.cs
- MagesTools 固定提交。MAGES/5pb 的 MPK 归档和 SCX 字符串导出/写回工具。https://github.com/fengberd/MagesTools/tree/3b73030ab6046fca64aa3850682e7c5d82d34bdf
- MagesTools SCXReader 固定源码。SC3 头、字符串表偏移和字符表读取。https://github.com/fengberd/MagesTools/blob/3b73030ab6046fca64aa3850682e7c5d82d34bdf/MagesLib/Script/SCXReader.cs
- MagesTools SCXString 固定源码。SCX token、换行和终止标记。https://github.com/fengberd/MagesTools/blob/3b73030ab6046fca64aa3850682e7c5d82d34bdf/MagesLib/Script/SCXString.cs
- MagesTools TextToken 固定源码。字符表映射、换行写回和未知字符失败路径。https://github.com/fengberd/MagesTools/blob/3b73030ab6046fca64aa3850682e7c5d82d34bdf/MagesLib/Script/Tokens/TextToken.cs
- MAGES hook 固定提交。针对 Steam 版 Steins;Gate 的 Frida 运行时观察入口。https://github.com/casept/mages-hook/tree/6f0a9854d6f1d50acd61e89bdf5da96c4bd654c8
- RxQLIE 固定提交。QLIE version.dll/TStream 封包观察，README 限定《Happy Live, Show Up!》。https://github.com/ZQF-ReVN/RxQLIE/tree/df8e2bde6ce18504757c4c145103937d852ec6ac
- QLIE pack tools 固定提交。美少女万华镜 QLie *.pack 和 DPNG 工具。https://github.com/ShadowGiraffe1333/qlie-pack-tools/tree/d70f14bf4974e62f2d1131eab568f8e0c0eeecb8
- TroubleDaysModdingUtilities 固定提交。Artemis AST 场景语法和文本生成工具。https://github.com/aerodevxp/TroubleDaysModdingUtilities/tree/1821e46f23dfcb4b274be0a01fd9800c3df8766b
- ArtemisFgComposer 固定提交。Artemis 立绘 PNG 元数据和 Lua 坐标合成工具。https://github.com/EienTokei/ArtemisFgComposer/tree/56552052765642cb9c1f876db409156654b34407
- EntisGLS Tools 固定提交。区分 1.x image 字符串和 2.x 到 3.x conststr 字符串区段。https://github.com/crskycode/EntisGLS_Tools/tree/ccc67f537f56302fedae91b12ad8eff5ce8b4d62
- EntisGLS SectionConstString 固定源码。2.x 到 3.x 常量字符串区段的计数和写回结构。https://github.com/crskycode/EntisGLS_Tools/blob/ccc67f537f56302fedae91b12ad8eff5ce8b4d62/CSXToolPlus/Sections/SectionConstString.cs
- rUGP Tools 固定提交。仅确认初版 DVD《MLA》的 RIO 对象查看路线。https://github.com/osmium76/rugptools/tree/3ff587416e41eeeee7122fb122c90f7a36c409dd
- arc_unpacker 固定提交。视觉小说归档解包和需要额外 decoder 参数的说明。https://github.com/vn-tools/arc_unpacker/tree/215154430ec138e7228b138c57940538017520a0
- pylivemaker。LMScript/LNS/LSB 读写工具源码。lmlsb CSV 的 UTF-8 选项与 LSB 内部 CP932 字符是两个不同边界。https://github.com/pmrowla/pylivemaker/tree/23a89395d2d30533bcf9bac79b2c2135b31d69d1
- TriggersTools.CatSystem2 Wiki 的 Grisaia UTF-8 transplant 案例。该页状态为 WIP 且涉及特定 CatSystem2 版本，不作为通用引擎补丁。https://github.com/trigger-segfault/TriggersTools.CatSystem2.wiki/blob/35a34b9f43484721a7d662a6889b6d4c5aa01f68/Case-3%3A-Grisaia-no-Kajitsu-UTF8-transplant.md
- MeguLit 第三方读取与文本捕获代码。README 将其用途描述为从日文原作获取台词并显示学习用释义。锁定的 profile/service 源码帮助定位候选脚本字段与文本捕获边界，不是商业 EXE 的内部 decoder 或 renderer 源码，也不是 GBK/UTF-8 编码补丁。https://github.com/ilynthn/MeguLit/tree/24523580a76f225ae1be14a30c8a8346650efc7c
- YuriSizuku 的系统字库与文字编码文章，包含 Windows 多字节/宽字符、`MultiByteToWideChar`、`CreateFontIndirectA`、字体枚举与 charset 线索。文章是教程与个案分析，固定地址不能跨版本使用。https://blog.schnee.moe/posts/GalgameReverse2/
- YuriSizuku 的自定义字库文章，分析 `font48.xtx` 的 XTX 图集、GRAY4 数据、Direct3D9 跟踪和重建脚本。图集格式和字符索引只属于示例游戏，不能证明其它引擎使用同一 renderer。https://blog.schnee.moe/posts/GalgameReverse3/
- YuriSizuku 的 Majiro v3 动态汉化文章，记录静态链接文件 I/O、MJO 解密后缓冲、文本偏移和显示前 hook。文章中的 VA 和调用约定只属于示例构建。https://blog.schnee.moe/posts/GalgameReverse6/

## 现代框架与社区本地化工具

- XUnity AutoTranslator README。插件框架、文本框架、配置、IL2CPP、手动翻译和再分发说明。https://github.com/bbepis/XUnity.AutoTranslator
- RPGMTranslate Documentation。RPG Maker 数据编辑/翻译工具文档入口。https://rpg-maker-translation-tools.github.io/rpgmtranslate/
- RPGMTranslate 项目。仓库声明旧项目开发停止并指向 Qt 后续项目。https://github.com/RPG-Maker-Translation-Tools/rpgmtranslate
- RPGMTranslate Qt。项目 README 入口。https://github.com/RPG-Maker-Translation-Tools/rpgmtranslate-qt
- Translator++ Docs。翻译编辑器项目文档。https://dreamsavior.net/docs/translator/
- Tyrano Games / VNTranslator。Tyrano 游戏的工具指南，作为社区工具参考。https://docs.vntranslator.com/user-guide/tyrano-games
- TyranoScript/TyranoBuilder Localization Kit。社区工具入口，先核对许可和兼容版本。https://github.com/KeenByte/tyrano-kit

## 细分引擎教程/社区资料

- RuneTranslate，NScripter / ONScripter translator。格式与工具向导。https://runetranslate.com/engines/nscripter
- RuneTranslate，YU-RIS engine translator。YPF/YSTB 说明。https://runetranslate.com/engines/yu-ris
- RuneTranslate，LiveMaker translator。LSB 说明。https://runetranslate.com/engines/livemaker
- Operation Bellflower，Adventures in the Ethornell Engine。系列文章，需以当前工具 README 与本地版本复核。https://www.operationbellflower.com/blog/adventures-in-the-ethornell-engine/part-4
- How to Translate a Visual Novel: A Complete Guide。流程概览，作为社区教程参考而非格式权威。https://vnpaths.com/how-to-translate-a-visual-novel/

## 采用原则

- 官方引擎文档用来确定项目级本地化路径。
- 工具 README 用来确定文件格式、命令、已知样本、版本边界和维护声明。
- 社区指南只作为发现工具/识别问题的入口。若教程只在某款游戏、某个旧版本或某种保护状态测试过，不将其当作通用引擎规则。
- 引擎矩阵中标明的细节优先以对应项目 README 为依据。没有公开工具或已验证说明的分支明确留作未知，不补造一套“全通杀”命令。

## 本轮固定源码快照

### 中文化补丁源码案例

以下两个固定提交被用于 references/runtime-cases 中逐文件核对。源码内容只证明该补丁项目写了哪些接口、地址和数据结构假设。除案例明确标出的作者自述外，本项目未取得对应商业 EXE 并独立运行补丁。

- YuriSizuku/GalgameReverse，提交 f464b803ae344b7e09a429786977e0ff10a19be2。包含 AdvHD、BGI、Hibiki/Yane、Majiro、NScripter、LiveMaker、YU-RIS、AZ System、CRIWARE 等特定游戏补丁源码。https://github.com/YuriSizuku/GalgameReverse/tree/f464b803ae344b7e09a429786977e0ff10a19be2
- regomne/chinesize，提交 0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f。包含 CatSystem2、Favorite、G1WIN/FFa、ACPX 等补丁项目。https://github.com/regomne/chinesize/tree/0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f
- 案例目录：[运行时补丁源码案例索引](runtime-cases/README.md)。每页单独描述补丁入口、实际活动的调用或机器码改动、文本/字体路径及版本限制。
- 固定提交另含 `project/krkr/src/krkr_hxv4_patch.cpp` 的 KiriKiri Z XP3 stream/font hook，以及 `entis_gls/hook_proj` 的解密后配置与 glyph hook。相应页面区分了资源流、字体和对话 decoder 层级。
- regomne/chinesize 固定提交的重点程序路径包括 `AdvPlayer/hook_proj2`、`DxLib/hook_proj`、`ExHIBIT/hook_proj2`、`FAVORITE/fav_hook2`、`Malie/hook`、`QLIE/hook_proj`、`Rugp/rugpHook` 和 `SystemC/hook`。各案例页只把源码安装表实际引用的函数称为活动 hook。
- [GalgameReverse（六）：Majiro v3 动态汉化分析](https://blog.schnee.moe/posts/GalgameReverse6/)记录静态链接文件 I/O hook、MJO 解密后结构、脚本内文本偏移和显示前替换路线。文章是单一游戏构建的动态分析教程，固定 VA 不能推广到其它版本。
- [Nomeluka/GalPatches 固定提交](https://github.com/Nomeluka/GalPatches/tree/0f02aa7b66c931c923fee2e0b3423dfae34919f9)包含 MAJOKOI/`PAL.dll` 的文本映射、运行时替换和字体/字形补丁源码。缺失的 `TEXT.dat` 与 `TEXTchs.dat` 输入、就地复制容量和目标版本需单独核实。
- [yuugiri-ky/GalgameCoding 固定提交](https://github.com/yuugiri-ky/GalgameCoding/tree/92ab4b03f26bcc3828fbb65103cc18de580b1276)含 GSIWin/Akeiro 与 Majiro/AISURUZUMA 的活动 DLL 补丁源码，以及《NUKITASHI2》ShiinaRio v2.50 动态分析教程。Akeiro 24 处边界补丁和文本替换表属于该构建；AISURUZUMA 主要修改固定标点、字体和 UI/注册表 A API；NUKITASHI2 的双层字符边界、GBK 与 Ruby 结果属于作者描述的单款构建。三个个案均未在本项目中对商业 EXE 独立复测。
- [Softpal ADV System 字符范围试验](https://blog.csdn.net/madonghyu/article/details/103572482)观察一个 `pal.dll` 构建中 `GetGlyphOutlineA` 前的双字节范围分支。作者明确表示三处范围修改仍属试验，不能作为 CP932/GB2312/GBK 的规范范围表。
- Majiro 与 Softpal 的引擎级整理页：[Majiro 运行时文字与动态替换路线](implementation-notes/majiro-runtime.md)和 [Softpal PAL 运行时文字与字形路线](implementation-notes/softpal-runtime.md)。二者分别合并固定源码案例与教程观察，但仍按作品/构建限定证据。
- 来源交叉核对方法：以固定提交 URL 对照案例列出的文件名和符号；源码没有显示调用边或目标版本哈希时，不从函数定义推导该 hook 已被调用，也不将个案推广成引擎通用做法。

下列源码已在临时研究目录读取并以提交号固定。它们分别证明相应公开实现的行为，不能直接证明商业原版 EXE 的行为。

- KiriKiri Z，krkrz/krkrz，fd5c4baa6a2ef5978db1bd043634351f48667daf。https://github.com/krkrz/krkrz/tree/fd5c4baa6a2ef5978db1bd043634351f48667daf
- ONScripter-EN，Galladite27/ONScripter-EN，3854ae86c19337991722059d2bed07cbcc847f6f。https://github.com/Galladite27/ONScripter-EN/tree/3854ae86c19337991722059d2bed07cbcc847f6f
- NScripter2，NaokiTakahashi/NScripter2，855f3576e0a75ee2e8a63a21883944f64611242d。公开 Lua 层的输入转换、UTF-16 长度和字体绘制参照，不能直接证明商业 EXE 的行为。https://github.com/NaokiTakahashi/NScripter2/tree/855f3576e0a75ee2e8a63a21883944f64611242d
- Ethornell 重实现，xmoezzz/ethornell-rs，957c0ee3598bfb794cceabb6de46e218224e7f08。https://github.com/xmoezzz/ethornell-rs/tree/957c0ee3598bfb794cceabb6de46e218224e7f08
- CMVS/CVNS 重实现，Shizuku-in/cmvs-rs，7887d98425ad15e22f993111d293fbc7a41ab54c。https://github.com/Shizuku-in/cmvs-rs/tree/7887d98425ad15e22f993111d293fbc7a41ab54c
- rlvm，eglaysher/rlvm，e38cda7783dc67539ce27901596ed93a2bb5c826。https://github.com/eglaysher/rlvm/tree/e38cda7783dc67539ce27901596ed93a2bb5c826
- siglus_rs，xmoezzz/siglus_rs，2f35771964d44332365dcea6df308482cc07e3b0。https://github.com/xmoezzz/siglus_rs/tree/2f35771964d44332365dcea6df308482cc07e3b0
- OpenNeXAS，kagaminehaku/OpenNeXAS，1bdbb98e4d1225d4bd492bd751f357cb83097ebe。https://github.com/kagaminehaku/OpenNeXAS/tree/1bdbb98e4d1225d4bd492bd751f357cb83097ebe
- OpenHSP，onitama/OpenHSP，3dbb8729dad53ee876fc681696c8fe542698860b。https://github.com/onitama/OpenHSP/tree/3dbb8729dad53ee876fc681696c8fe542698860b
- XSystem4，nunuhara/xsystem4，d3aa29d01e740d00c160dfb9a14b445cd6a8167c。https://github.com/nunuhara/xsystem4/tree/d3aa29d01e740d00c160dfb9a14b445cd6a8167c
- yuris-kernel，NotFaceGUI/yuris-kernel，c7bac2ef231fdec8e0d2b7bdab0431a046457832。https://github.com/NotFaceGUI/yuris-kernel/tree/c7bac2ef231fdec8e0d2b7bdab0431a046457832

GARbro 表已经规范化保存于 [garbro-source.json](../sources/garbro-source.json)，其中保留原始网址、快照校验值、格式字段、签名、测试标题和 Create 标记。scripts/build_catalog.py 只读取这份结构化资料，不依赖网页快照。
