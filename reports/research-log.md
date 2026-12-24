# 调研日志与证据边界

## 检索范围

本轮以英文、中文和日文关键词交叉检索了以下主题：

- visual novel translation EXE CP932 UTF-8 GBK
- galgame EXE code page TextOutA TextOutW DrawTextA
- 美少女游戏 中国語化 文字コード Shift_JIS フォント パッチ
- KiriKiri/KAG、NScripter/ONScripter、BGI/Ethornell、CatSystem2、SiglusEngine、YU-RIS、Majiro、Malie、EntisGLS、RealLive、CMVS/CVNS、NeXAS、AliceSoft System 4
- Windows MultiByteToWideChar、WideCharToMultiByte、CP932、CP936、CP_UTF8、UTF-8 active code page、GDI 字形测量
- Ren'Py、TyranoScript、RPG Maker、Unity、Unreal、Godot、Electron 的官方本地化路径

搜索结果中有大量资源提取、封包浏览、脚本导出和翻译编辑器项目。它们可用于识别候选数据文件，但没有因“能解包”就被当作原版 EXE 运行时证据。针对闭源商业 EXE 的通用“把日文 EXE 改成 GBK/UTF-8”教程没有形成可以跨版本复验的统一方法，因此各名称页把原版运行时状态留为待验证。

## 直接源码证据

- KiriKiri Z 的 TextStream.cpp 直接列出 UTF-8 BOM、UTF-8 和 Shift_JIS 分支，PreprocessorDefinitions.md 说明默认选择。该源码没有被写成 GBK 支持。
- ONScripter-EN README 将 UTF-8 模式标成实验性，并给出 0.utf、0.utf.txt、pscript.dat 等触发文件名。Encoding、FontInfo 和文本布局代码显示 CP932/UTF-8 分支与像素长度处理。
- Ethornell Rust 重实现把 system_nls 和 scenario nls 分开解析，公开测试覆盖 sjis、gbk、utf8 和 CJK 字体选择。
- CMVS Rust 重实现的 text_codec.rs 公开列出 shift-jis、gbk、utf-8、encoding.txt 和探测测试。
- rlvm 的 string_utilities.h 明确把 CP932、CP936 transformation 和 Shift-JIS 字符步进分开。
- siglus_rs 的 AVG32 子 crate 有 GBK/Big5/UTF-8 NLS 和布局测试。该测试不能推导到 SiglusEngine 原版 EXE。
- OpenNeXAS 明确写出 CP932 到 UTF-8、UTF-8/UTF-32 以及 UTF-8 byte length 的边界。
- XSystem4 兼容说明给出 GBK 配置和中文字体示例。配置属于 interpreter，不是官方原版 EXE 选项。
- yuris-kernel README 同时列出 GBK、UTF-8、CP932 tunnel、运行时翻译和补丁字体，并明确不支持 exe/DLL injection 与自动写回 YPF。

## 反例记录

- GARbro 支持表的 Create 列是资源格式能力，不是 EXE patch 能力。
- VNTranslationTools 的支持矩阵是脚本/资源提取与写回能力，不是所有列出的引擎都存在原版运行时编码修改。
- hook.ini、patch font、runtime translation、loose-file override 和重实现配置都各自属于不同的补丁层。术语相同不能推出 DLL 注入或 EXE 改码。
- Windows UTF-8 active code page 只影响依赖活动代码页的窄 API。它不修改硬编码 CP932 解码器、自定义字库、文件内容和长度字段。

## 版本案例的追加核验

- 直接读了 TriggersTools.CatSystem2 Wiki 的固定版本 Case 3 和 Engine Transplants 页面。Case 3 明确自标 WIP，并列出目标游戏、引擎版本、FES 字符串类型 STRING/LOGSTRING/NVSTRING 与 UTF-8 变体、#STRLAYOUT 和字体设置。该案例是特定版本的 runtime transplant，不是所有 CatSystem2 EXE 的通用改码法。
- LiveMaker 中文教程的工作流把 CSV 保存为 UTF-8-SIG，但其译文最终经 JIS/CP932 mapping、字体替换后进入 LSB。固定 pylivemaker 源码进一步确认 TWdChar 逐字 CP932 编解码，CSV 编码开关只控制外围文件。lmpatch 重建包含 LSB 的 LiveMaker archive，不改游戏 decoder 或 GDI API。
- 检索到的标题“引擎翻译教程”中有不少只有资源抽取/重封装步骤。此轮只把能核验到脚本编码对象、运行时字体绘制或版本案例内容的细节归入专门页面，并保留来源类型和版本边界。

## 时间与验证记录

调研日志记录的首个时间点为 2026-12-21 18:57（桌面本地时区 UTC+08:00）。本轮任务横跨 2026-12-21 至 2026-12-22。日志只纳入源码检索/阅读、文档编写和运行验证，不将等待计作研究。当前材料没有按分钟计量主动工作时长的独立计时器，因此不把墙钟间隔当作主动工时。Windows harness 在当前主机上通过了 CP932、CP936、UTF-8 严格转换、不可表示字符拒绝、非法 UTF-8 拒绝和 Microsoft YaHei GDI 测宽。它没有使用商业游戏样本。

## 面向 EXE 运行时的结构与出处复核

### 固定提交中的运行时补丁源码

- 逐份检查 YuriSizuku/GalgameReverse 提交 `f464b803ae344b7e09a429786977e0ff10a19be2` 与 regomne/chinesize 提交 `0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f` 下的补丁源码，建立 25 篇独立案例页。用递归仓库树定位 `patch`、`hook` 和 translation 相关的候选源码后，再按固定路径检查函数体与安装表。记录对象是程序内的代码页参数、IAT/inline hook、引擎内字符分类表、脚本指针、VM token、字体选择和 glyph API。它们与“能否从归档提取文本”是不同问题。
- G1WIN 源码核对了 `GetTextExtentPoint32A`/`TextOutA` 周边及按字节推进逻辑，指出不能只替换 codepage 而保留日文步进。NScripter 核对到 codepage 参数为 0 才覆写为 936，显式非零参数不变。CatSystem2 旧 hook 的转换入口只把 932 改为 936。
- Majiro 页面记录 `usegbk`、内嵌 SJIS 字符分类表替换和指令立即数字节修改，不把它描述成 `MultiByteToWideChar` 通用 hook。YU-RIS 页面记录内嵌表扫描/替换与字体参数，未推导为通用 decoder hook。LiveMaker `aikimi.exe` 页面把固定 codepage 参数、两个固定字符串及未证实的文件重定向接线分开。
- 新审的 Majiro Winter Polaris 实验按 MJO 脚本字符串地址找 `.ftexts` 项，并尝试把输出变成 GB2312。函数先复制原节点到显示缓冲，虽读取 white/translation node 却未复制其文本；另有 `TextOutA_hook` 函数但未在安装表接线。ExHIBIT `soraironoorgan_patch.c` 对 `sc00.dll!MultiByteToWideChar` 的 hook 原样转发 codepage，字体 hook 改 GB2312 charset/SimHei。另一 ExHIBIT patch 在活动表 hook `_setmbcp` 为 936，并 hook固定 resident.dll 内部的加载、命令和追加路径。
- QLIE 源码的活动项只证明 ANSI/Unicode 字体枚举路径改 charset。UTF-8/BOM `MyMBCS` 安装项被注释，UTF-8 分支写了 `CodePage == CP_UTF8` 而非赋值，且后续翻译代码位于原函数 return 之后。未把这些实现缺陷改写成“支持 UTF-8”。
- DxLib 活动内部转换函数只处理 format 936 到 1200 的路线，字形/字体 codepage 返回值还需联动。函数存在 GBK 双字节范围缺口，font-table 读取边界也未验证。Malie 改的是 VM 已生成宽串，按文本 token 分段并以脚本/字符串偏移查译文；其静态 1024-unit 缓冲在 memcpy 前无界限检查。rUGP 的活动范围是字体 charset 和 glyph outline 参数映射。SystemC 的 GBK decode helper 不在活动 hook 路径。
- KiriKiri HXv4 版本补丁在 `TVPCreateStream` 路径重定向 XP3，并按设置改 W 字体 charset/name 与注册 font file。其 CP_UTF8 转换只服务日志，不是游戏脚本 decoder。Entis GLS 案例在固定解密 call-site 注入配置 XML 并改特定 `GetGlyphOutlineW` 字符，属于资源加载和 glyph 路径。
- KiriKiri `sdhime_patch.c` 是单游戏 CP936/XP3 patch 路径 hook，和 KiriKiri Z 上游 UTF-8 文本流实现分开。CRIWARE《祝姫》源码改字体和文件访问，不作为 decoder 改码案例。System-NNN 案例仅为运行时图片覆盖。
- 公开代码页是固定提交的逐文件引用。目标商品 EXE 的文件哈希、运行环境和成功截图尚未取得的案例均标为源码观察或补丁作者说明，不写作本项目实测。

### 独立 EXE 实验路径

- 阅读并执行 `examples/scene_player.cpp` 与 `examples/run_exe_lab.py` 的受控路径。最小运行时按 EXE 内的 CP 字段解码输入，解析简单转义控制符，使用 GDI W API 测量和绘制，再由像素宽度换行。Python driver 只改新编译测试 EXE 自己的 `.vntext` 数据记录，并比对 CP932 原版、CP936 和 UTF-8 两种输出。
- 这个 lab 的设计把“码页字段变化”与“窄字节输入到 Unicode、布局、字形和绘制”放在可运行链路中，检验跨边界的数据表示。它不含任何商业引擎的结构、偏移或保护处理，不能替代目标 EXE 调试。
 - 2026-12-22 在 Windows 主机对 `run_exe_lab.py --arch x86` 与 `--arch x64` 分别执行成功。CP932 原版数据记录不变，派生 EXE 的 CP936/UTF-8 输入能解码成相同 Unicode 台词，GDI 像素宽度驱动换行且 glyph/DIB 像素检查通过。ACP=936 环境下，显式 CP932 仍把 GBK bytes 解成错误文本，作为“改活动代码页不等于改程序 decoder”的负向对照。

### GARbro 名称与公开实现的边界

- 重新检查 GARbro 名称页的角色：472 行归档格式条目、236 个 Brand/Engine 字段名称、529 次名称关联和 27 个资源 Create 标记。README 和覆盖报告现在明示 236 页是原表标签数量，表中的名字可能是品牌/发行商/别名；不再把它称作已核实的全部 Galgame 引擎。
- 精确复核 MeguLit 固定提交 24523580a76f225ae1be14a30c8a8346650efc7c 的 README 与 18 份 profile/service 对应源码。README 将其定位为从游戏文字中显示阅读用释义的第三方工具。独立路径检查确认 36 个源码文件都属于该提交。索引的 scope 和所有页面标题明确将其限定为第三方读取/捕获观察；发现 Softpal 的两条 URL 顺序错误后按文件路径修复，并在校验器加入路径到 URL 的断言。
- 每个 GARbro 标签页删去重复的资源读取器类/源码细节清单，集中放入 garbro-reader-map.json 的资源层索引。名称页保留原格式字段和签名作为输入候选，使页面重心留给目标进程的编码、长度、测宽和绘图核验。
- 增加 runtime-branch-tracing.md。基于 Microsoft Learn 对 GDI A/W、字符测宽、字体 outline 和 DirectWrite layout 接口的文档，逐步记录调用栈、输入指针、长度、代码页、测宽 API 与绘制 API；并说明 A-to-W 补丁必须转换缓冲区且按 UTF-16 更新计数。7 个 Microsoft API 文档的直接 HEAD 请求都返回 HTTP 200。
- 复核 Ethornell Rust 固定提交 957c0ee3598bfb794cceabb6de46e218224e7f08 的 README 和 text_encoding.rs。源码明示它是 reimplementation；其 system_nls、scenario nls、GBK、UTF-8 配置与 CJK 字体 fallback 只归属于该实现。
- 修正 examples/README.md 对本机编译器的错误描述。harness 使用 Python 3 ctypes 调用 Windows API，可以直接运行，不需要 Visual Studio/C++ 编译器。

### 新增的运行时源码与教程核对

- 直接读取 YuriSizuku 的 Majiro v3 动态汉化文章全文。区分文章所示的 `scenario.arc`/MJO 动态调试步骤与仓库中 Winter Polaris 的另一份固定源码，记录静态链接 `fopen`/`fread` 返回地址、解密后 MJO 缓冲、当前脚本文本偏移和显示前 hook 的方法及兼容性注意事项。
- 固定 Nomeluka/GalPatches 提交 `0f02aa7b66c931c923fee2e0b3423dfae34919f9`，逐文件检查 MAJOKOI 的 `patch.cpp`、`buildpatch.cpp` 和补丁说明。证据显示其替换 DLL 以脚本位置索引译文并原位 memcpy，`PAL.dll` 路线区分 `DEFAULT_FONT.dat` 位图与 `GetGlyphOutlineA` 系统字体位图；补丁说明另列 `MAJOKOI.exe` 字符范围检查修改。缺失文本输入、绝对地址与缓冲容量均没有被视作已验证。
- 读取 madonghyu 的 Softpal ADV System 文章正文，记录另一个 `pal.dll` 构建在 `GetGlyphOutlineA` 前执行字节范围判断的案例。作者说明修改分支尚不完全理解，故将其作为字符步进诊断线索并标注实验状态。
- 补充 Softpal 名称页到独立运行时个案的路由，并修复生成器，使已映射的实现/版本笔记以本地链接出现在各名称页。

- 新增 `references/tutorials/yurisizuku-reverse-series.md`，核对 YuriSizuku 的系统字库/代码页、自定义 XTX 图集和 Majiro v3 动态汉化文章。内容记录 `MultiByteToWideChar`、`CreateFontIndirectA`/`lfCharSet`、字体枚举、`GetGlyphOutlineA` 前置范围判断、Direct3D9 字库纹理、静态链接 `fopen`/`fread`、MJO 解密缓冲和显示前替换路径。
- 新增 Majiro 与 Softpal 两篇引擎级实现笔记，并将对应 GARbro 名称页连接到实现笔记和固定作品案例。Majiro 页区分 MJO opcode/脚本地址、动态显示 hook、字符分类表和 GB2312 写回，Softpal 页区分 `PAL.dll` 内置位图、系统字体/glyph 和字符范围试验。
- 重新生成 236 个名称页。生成器输出 15 个实现笔记页、3 个补充运行时页、20 个运行时案例页、20 个第三方读取线索页和 168 个唯一格式读取器页。名称页新增“证据状态”段，避免把格式线索或第三方 reader 当作 EXE 证据。
- 当时验证通过。GARbro 472 行/236 页/529 个本地目录关联，固定快照 SHA-256 `0836ac181204b90569064e6ce5b2f93c3710dbb8c048b4443308dad0bc82da7e`，26 个独立运行时案例页、22 条案例路由、1,999 条有效本地 Markdown 链接。Win32 harness、`run_exe_lab.py --arch x86` 与 `--arch x64` 均通过。新增三案后的当前验证见下方。

### 补入直接运行时修改证据

- 核对 `yuugiri-ky/GalgameCoding` 固定提交 `92ab4b03f26bcc3828fbb65103cc18de580b1276` 的仓库说明、Akeiro `dllmain.cpp`/`str.h`、Majiro AISURUZUMA `dllmain.cpp` 与《NUKITASHI2》教程全文。该仓库直接列出活动的进程补丁安装路径，来源层次与 GARbro reader 清楚分开。
- 新增《NUKITASHI2》运行时 GBK 个案，沿 `sub_405940` 资源缓冲、主程序与 `start.scn` 两层 CP932 边界、括号常量和 Ruby VM 分支记录。教程称修改后 GBK 对话和 Ruby 可显示，本项目没有商品 EXE/哈希或独立复跑，故按作者报告标注。
- 新增 GSIWin/Akeiro 补丁源码个案，审计 `InstallDBCSPatch` 的 24 个 RVA、脚本 copy 修改、固定 CP936 字符串引用、活动字体/资源路由补丁和实际按 CP932 解码的 `MessageBoxA` hook。动态字符串引用扫描函数在安装路径中被注释，未作为活动实现报告。
- 新增 Majiro AISURUZUMA 个案，记录字体 charset/SimHei、选定 CP936 标点和立即数，以及 Reg* / MessageBox A-to-W wrapper。将这些内容限定为固定作品窄字节常量与 UI/路径适配，没有声称完整脚本 decoder 已变为 GBK。
- 增加 Silky/GSIWin 与 ShiinaRio 两篇实现笔记，更新名称路由为 29 篇案例、25 条路由与 22 个 GARbro 标签。实际源码/教程可定位运行时修改的标签比此前增加，但闭源条目的独立商业版本和实测仍未覆盖。
- 重建并验证固定 GARbro 快照后，确认 472 条记录、236 个独立名称页、529 次名称关联和 27 个 Create 标记仍一致；当前有 29 篇案例、25 条路由、22 个独立名称页关联和 2,021 条有效本地 Markdown 链接。`build_catalog.py check`、`verify_project.py`、Win32 harness、x86 lab 与 x64 lab 均通过。

## 外部资料本地移植

- 初轮盘点 Skill 文档中的外部引用，按去除片段标识后的网址得到 170 个去重来源，覆盖官方文档、博客、社区教程、工具 README、固定提交源码和仓库入口。
- 初轮新增 scripts/archive_sources.py，保存可读文字、固定提交源码、仓库页面和每条记录的抓取元数据与 SHA-256。初轮有 169 个来源已有本地内容，1 个历史提交所有候选地址返回 HTTP 404，目录内保存状态说明。
- 新增 references/local-library/，由本地资料库入口、Windows 文本运行时、现代引擎与项目本地化、资源工具与本地化工作流、运行时案例总览、上游实现与源码路线、本地存档与证据追踪和来源索引组成。
- 更新 SKILL.md 与 README.md，将本地资料库放到任务入口和证据路由前面。来源索引为每条归档记录连接已有的名称页、运行时案例、教程和实现笔记。
- build_local_library.py 和 verify_project.py 已运行通过。初轮项目验证包含 170 条来源记录、169 个已归档来源、1 个不可访问来源和 2,705 条有效本地 Markdown 链接。

## 本轮追加的资料与自动迭代

- 固定核对 Yamato6/VNTools 的九类脚本/资源路线，补充 FVP、Yeti、AdvHD、NeXAS、CatSystem2、BGI/Ethornell、KiriKiri 2、SiglusEngine 和 CrossChannel FS Engine 的中文路由。
- 固定核对 MagesTools 的 SCX reader/writer、EntisGLS Tools 的 CSX 区段、RxQLIE、QLIE pack tools、Artemis AST 工具、Artemis 立绘合成器、rUGP Tools 和 arc_unpacker，新增传统/专用引擎调查路由与补充引擎页。
- 现代框架新增统一路由表，覆盖 Ren'Py、Tyrano、RPG Maker、Unity、Unreal、Godot、Electron/WebView 和原生 Win32 的资源层、运行时层、字体层与失败定位。
- 当前本地来源清单为 193 条，其中 192 条有正文、固定提交文本或结构化资料，1 条不可访问。新增来源仍以平铺 Markdown 资料卡片保存，不生成原始 HTML、哈希目录或原始提交文件夹。
- 自动迭代增加 prepare 命令，能从真实目标文件计算 SHA-256 并生成报告草稿。validate 和 apply 仍要求实际 decoder、四类长度、字体、绘制、回归证据和适用边界，提交后自动更新版本记录、引擎适配页和名称页路由。
- 完整刷新入口为 scripts/refresh_local_library.py。追加格式矩阵和 System-NNN 路线后最近一次校验为 GARbro 472 行、236 个名称页、29 个运行时案例页、197 个来源卡片、196 个可用来源、1 个不可访问来源、2,472 条本地 Markdown 链接和 19 个补充引擎页。校验结果写入 reports/project-verification.json。

## 2026-12-24 追加的格式资料蒸馏

- 固定核对归档的 arcusmaximus/VNTranslationTools README，确认其支持表、命令行格式选择、只放原始场景文件的输入约束、names.xml 预填充、单宽/比例字体换行器、CP932/SJIS tunneling、sjis_ext.bin 和 VNTextProxy 的代理能力。
- 没有把支持表写成运行时兼容清单。新增页面按“资源格式候选、写回与变长边界、换行、代理 DLL、目标 EXE 复核”重排，涵盖 AdvHD、ArcGameEngine、Artemis、Cyberworks、KaGuYa、KiriKiri、Majiro、Musica、Mware、Propeller、RealLive、Ren'Py、SH System、Silky's/AI6WIN、Qlie、Softpal、SystemNNN、TmrHiroAdvSystem、Whale 和 YU-RIS 等路线。
- 目前 16 个 GARbro 名称页会得到工具矩阵关联或相关调查入口。ArcGameEngine、Whale 等不在 GARbro 标签表中的名称只保留在矩阵，不增加虚假的格式页。
- VNTextProxy 资料只支持 README 所写的 TextOutA、ID2D1RenderTarget::DrawText、同名字体加载、代理 DLL 和游戏专用 hook 范围。实战还必须确认目标程序是否经过同一 API、代理是否实际加载、测宽与绘制长度是否匹配。
- 运行 scripts/build_catalog.py check、scripts/verify_project.py 和 quick_validate.py 后，当前校验为 GARbro 472 行、236 个名称页、29 个运行时案例页、197 个来源卡片、196 个可用来源、1 个不可访问来源、2,472 条本地 Markdown 链接和 19 个补充引擎页。

## 2026-12-24 codeX RScript 与 Liar-soft 路线

- 通过 GitHub 固定提交核对 TesterTesterov/gscScriptCompAndDecompiler 的 README，确认 codeX RScript 也被称为 Liar-soft Engine 或 raiL-soft Engine，工具围绕 .gsc 反汇编、编译和重建，并列出有限的测试作品。
- 固定核对 EusthEnoptEron/RaiLTools 提交 cad296272c6f46596ba157eeca83da7180e4ea35c 的 README、GscFile、CommandTranslator、XflArchive 和 LwgCanvas。资料明确了 GSC 九个大端头字段、CP932 NUL 字符串表、0x51 文本命令、XFL/LWG 魔数与条目字段。内容已蒸馏到 [codeX RScript / Liar-soft 工具链路线](../references/implementation-notes/codex-rscript-liar-soft.md)。
- Liar-soft GARbro 名称页已自动挂接该路线。它仍属于工具与格式层证据，原版商业 EXE 的 decoder、测宽、字体和绘制路径必须按目标哈希重新验证。
- 这次中间刷新快照为 472 条 GARbro 记录、236 个名称页、29 篇运行时案例、217 个来源卡片、216 个可用来源、1 个不可访问来源、2,536 条本地 Markdown 链接和 19 个补充引擎页。后续名称页排版和入口文档又进行了同步，最新值见文末的最终同步记录。经验数据仍为 0 条，未写入虚构的商业游戏成功记录。

## 运行时主线最终同步

- 重新校正入口文档后，Skill 的默认顺序是先固定目标 EXE/DLL、跟踪 decoder、字符边界、四类长度、测宽、字体和最终绘制，再按需读取资源格式资料。解包器、脚本导出器和封包工具只承担输入定位与离线样本准备。
- 名称页生成器已修正运行时步骤编号。每页现在先显示证据层级，再给出与目标版本哈希绑定的运行时调查顺序，资源读取器不会被写成 EXE 编码结论。
- 最新项目校验为 472 条 GARbro 记录、236 个名称页、529 次名称关联、27 个 Create 标记、29 篇运行时案例、25 条运行时案例路由、22 个关联运行时名称页、217 个来源资料卡片、216 个可用来源、1 个不可访问来源和 2,794 条有效本地 Markdown 链接。补充引擎目录包含 18 个路线页和 1 个索引页。
- 自动迭代校验现在要求 evidence 至少有一项，并继续要求目标文件 SHA-256、实际 runtime decoder、输入/内部/测宽/绘制长度、字体、绘制路径和通过的回归证据。experience-records.json 保持空记录。
- 自动迭代脚本新增 match 命令，按目标文件 SHA-256 返回 exact 或 partial 历史记录。它只提供版本级复核入口，不自动把历史补丁应用到新目标。修订同一目标构建时，--replace 会保留原记录 ID，避免验证日期变化产生重复记录。

## 2026-12-24 编码运行时范围校正

- 新增 [EXE/DLL 文本编码改动决策](../references/exe-encoding-change.md)，按乱码、替代符、字符截断、布局和缺字症状路由到 decoder、长度、测宽或 glyph 边界。
- 重写 Skill 与 README 的默认阅读路径，先处理 EXE/DLL 文本编码链。资源目录、格式索引和框架路线保留为运行时输入缺口或模块证据触发的附属资料。
- 自动迭代改为维护作品级运行时记录和引擎适配页。版本经验不再回写到 GARbro 资源名称页。
- 在隔离副本验证 prepare、缺少证据拒绝、validate、证据改动拒绝、apply、作品记录与适配页生成，以及资源名称页保持不变。
- 当前项目检查通过。来源刷新检查了 234 个网址，0 个刷新失败，0 个来源被判定为过期。GARbro 472 行和 236 名称页、29 篇运行时案例、234 个来源卡片、233 个可用来源、1 个不可访问来源、2,839 条本地 Markdown 链接和 19 个补充运行时页面均通过结构检查。Win32 harness 和 x86/x64 EXE 样例实验均通过，实战记录仍为空。

## 2026-12-24 运行时主线边界二次校正

- 用户复核后确认本 Skill 的主要交付是指定 EXE/DLL 的文本运行时编码与显示修正。入口文档新增[任务边界与交付判定](../references/scope-boundary.md)，把运行时核心、输入来源调查和背景路线资料分成三层，并列出每层的进入条件、产物和证据来源。
- 实现笔记索引拆成“运行时路线”和“输入来源与工具路线”。项目型路线页增加进入条件和读取结果判定，格式页、解包器和脚本工具继续作为输入候选使用，目标版本的 decoder、长度、测宽、字体和绘制仍由 EXE/DLL 调用证据确认。
- 自动迭代脚本的重复记录分支现在也包含生成文档的回滚路径。隔离临时目录分别模拟成功记录和失败观察的重复重生成，第一次项目校验失败后，原有 Markdown 文件均恢复，随后校验调用正常完成。
- 当前校验结果为 70 页文档、834 条有效本地 Markdown 链接、29 篇运行时案例、203 个来源资料卡片、203 个可用来源、0 个不可访问来源、0 个文档审计问题。经验记录和失败观察仍为空。

## 2026-12-24 运行时主线与本地来源清理

- 用户复核后再次确认目标是修改 EXE/DLL 的文本运行时编码与显示链。运行时核心 README 增加直白说明，SKILL.md 增加硬性资料门槛。只有观察到实际文件 I/O、模块／字符串对象／资源 ID／解密缓冲区，或明确缺少输入字节与记录边界时，才打开引擎、格式和解包资料。
- 新增 FelineSystem2 与 KatzeSystem2 的本地来源卡片，并把它们限定为 CatSystem2 的公开重实现和输入／对象边界参考。没有把它们写成商业 CatSystem2 EXE 的 decoder、长度、字体或绘制证据。
- 清理 31 张不在当前 source-records.json 中的孤立来源卡片。verify_project.py 现在要求 source-notes 目录与来源记录一一对应，避免旧生成残留再次让资料索引失真。
- 当前项目检查通过。GARbro 472 行、236 个资源标签、29 篇运行时案例、205 个本地来源卡片、205 个可用来源、0 个不可访问来源、70 页文档、890 条有效本地 Markdown 链接和 19 个补充运行时页面均通过结构检查。经验记录和失败观察仍为空。
