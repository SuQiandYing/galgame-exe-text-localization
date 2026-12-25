# 按需路由：引擎路线与证据矩阵

这张表用于在已经观察到目标程序线索后选择本地资料。它描述调查入口和证据边界，不把文件扩展名或工具支持项当作目标 EXE/DLL 的编码结论。

## 使用顺序

1. 先固定目标 EXE/DLL、架构、实际加载模块和 SHA-256。
2. 用一条游戏内可见文本定位 decoder、内部字符串、测宽、字形和绘制调用。
3. 根据已经观察到的项目、模块或文件线索选择表中的路线页。
4. 只在输入来源或字段边界仍不清楚时读取资源资料。
5. 把路线页的观察翻译成目标版本的调用证据，再决定补丁位置。

## 路由矩阵

| 运行时族 | 识别线索 | 首读资料 | 首个运行时观察点 | 资源资料能回答的范围 | 适配上限 |
|---|---|---|---|---|---|
| 原生 Win32 或自定义 renderer | GDI、DirectWrite、SDL、FreeType、D3D 字库或私有 atlas | [原生 Win32](supplemental/native-win32.md) | decoder 到 A/W、layout、glyph lookup 和 draw 的连续调用链 | 文件输入、脚本结构和字库候选 | 目标构建的调用约定和文件哈希 |
| AdvHD / WillPlus | AdvHD 脚本、WSC、WS2 或版本内 API hook | [AdvHD 案例](../runtime-cases/advhd-v1-v2.md) 与 [传统路线](../implementation-notes/legacy-engine-routing.md) | code page 参数、ANSI/Unicode 转换、字符表和字体 hook | 脚本字段、跳转迁移和资源覆盖 | 指定版本、模块位数和实际安装的 hook |
| BGI / Ethornell | Buriko 脚本、Ethornell 文件或 03 文本记录 | [Ethornell 实现](../implementation-notes/ethornell-reimplementation.md) | 脚本解密后的文本对象、NUL 边界、测宽和字体 fallback | 脚本区段、记录结构和写回偏移 | 目标作品的脚本版本和显示路径 |
| CatSystem2 | CST、FES 字符串、CS2 运行时或 UTF-8 移植线索 | [CatSystem2 UTF-8 路线](../implementation-notes/catsystem2-utf8-transplant.md) 与 [CP936 个案](../runtime-cases/catsystem2-cp936.md) | STRING、LOGSTRING、NVSTRING 的 decoder、长度和绘制调用 | CST 字段、字符串类型和资源覆盖 | 具体 CatSystem2 版本和调用点 |
| KiriKiri / KAG | XP3、KS、SCN、KAG 标签或 TJS | [KiriKiri Z](../implementation-notes/kirikiriz.md) 与 [HXv4 个案](../runtime-cases/kirikiriz-hxv4-stream-font.md) | XP3 流返回、脚本字符串、标签解析、字体和 glyph hook | XP3 流、脚本标签和覆盖顺序 | 目标构建的插件、流路径和字体实现 |
| Majiro v3 | MJO、MJS、Majiro VM 或动态替换入口 | [Majiro 运行时](../implementation-notes/majiro-runtime.md) 与 [码页表案例](../runtime-cases/majiro-codepage-table.md) | MJO 解密缓冲、VM 字符串、内嵌字符分类表和最终显示调用 | MJO 结构、脚本地址和离线替换样本 | 目标作品、MJO 代际和 hook 是否接通 |
| Softpal PAL | PAL.dll、文本表、位图字库或 GetGlyphOutlineA | [Softpal 运行时](../implementation-notes/softpal-runtime.md) 与 [字体边界案例](../runtime-cases/softpal-pal-font-and-boundary.md) | 字符范围判断、glyph lookup、字体 advance 和绘制 | PAL 资源、字库格式和字符范围候选 | 单个构建的字体和 glyph 路径 |
| ShiinaRio / GSIWin / Silky's | SCN、GSIWin、MES、MAP 或 DBCS 分支 | [ShiinaRio 路线](../implementation-notes/shiina-rio-runtime.md) 与 [GSIWin 案例](../runtime-cases/silky-gsiwin-akeiro.md) | 主 EXE 与脚本输入的 decoder、DBCS 步进、Ruby、字体和 hook | 脚本记录、资源路由和字节边界候选 | 指定作品、构建和脚本版本 |
| YU-RIS | YPF、YSTB、YBN 或内嵌字符表 | [YU-RIS 实现](../implementation-notes/yuris-kernel.md) 与 [表和字体案例](../runtime-cases/yuris-table-and-font.md) | YBN/YSTB 字符边界、CP932 tunnel、字符表、测宽和字体 | YPF/YSTB 结构、密钥和表候选 | 目标 YU-RIS 代际、表版本和 draw 路径 |
| LiveMaker / RealLive / ONScripter | LSB、TXT、ONS 脚本或对应 VM | [LiveMaker 路线](../implementation-notes/livemaker-cp932-jis-font.md)、[RealLive](../implementation-notes/reallive.md) 和 [ONScripter](../implementation-notes/onscripter-en.md) | VM 字符串、CP932 边界、JIS 字体、测宽和历史路径 | 脚本记录、控制码和写回候选 | 各项目版本的 VM、字体和布局实现 |
| NScripter2 公开实现 | basic.utf8_flag、encoding.ansi_to_utf8、encoding.utf8_to_utf16、font.put | [NScripter2 运行时参照](../implementation-notes/nscripter2.md) | 文件转换、UTF-16 长度、逐字符步进、Ruby、换行和字体对象 | 00.txt 至 99.txt 的读取和脚本输入样本 | 固定提交的 Lua 层，商业构建仍需独立验证 |
| FVP | 0x0E 字符串、对白调用和已读偏移 | [短引用与排版展开](../utf8-workflow.md) | 脚本内存、标点表、正文、字体标签和绘制 | 原始指令长度、键和短记录 | 标记冲突、旧档和选字菜单 |
| QLIE | 按路径分行、Delphi 字符串、字形缓存 | [双字节映射和 VCL](supplemental/qlie.md) | 两处步进、缓存未命中、绘制、窗体属性与事件 | 原始行号、前缀和字码占用 | 字典、字体槽、标题刷新和按钮动作 |
| Artemis | 配置、场景、行标签表和回看层 | [原生模式与首层初始化](supplemental/artemis.md) | 模式传递、字符步进、宽字形和 advance | 外置优先级、脚本与场景索引 | 引擎版本、构造时机和读档重建 |
| Entis GLS | CSX、脚本流和内部文本对象 | [传统路线](../implementation-notes/legacy-engine-routing.md) 与 [项目补充路线](supplemental/entis-gls.md) | 资源返回点到内部文本对象，再到 decoder、layout 和 glyph | 容器、区段和写回结构 | 版本、资源加载顺序和原生模块 |
| MAGES / 5pb / System-NNN | SCX、SC3、NNN、SPT 或字符串表 | [MAGES 补充路线](supplemental/mages.md) 与 [System-NNN](../implementation-notes/systemnnn-tools.md) | token 字符表、字符串表偏移、控制码、测宽和绘制 | token、字符串表、索引和重定位 | 目标版本的字符表、表项和 renderer |
| Unity Mono / IL2CPP | UnityPlayer、GameAssembly、global-metadata、TMP | [Unity 运行时诊断](supplemental/unity-runtime-diagnostics.md) | C# UTF-16 到 UI/TMP 的边界、native plugin、Font Asset 和 atlas | Localization、AssetBundle、Addressables 和字体资产 | Unity 版本、程序集或 metadata、场景生命周期 |
| Unreal Engine | FText、String Table、locres、Slate、UMG 或 Pak | [Unreal Engine](supplemental/unreal-engine.md) | FText 到 Slate/UMG、字体 asset、Culture 和布局 | locres、Pak、DataTable、蓝图和字体资产 | 目标项目构建、Culture 和 Slate 路径 |
| Ren'Py / TyranoScript / Electron | Python/脚本翻译、HTML/JS、WebView、Canvas 或 DOM | [项目型补充路线](supplemental/README.md) | 脚本字符串到 displayable、Canvas、CSS 字体或 native addon | 归档、JSON、脚本、ASAR 和字体配置 | 发行包版本、插件、preload 和 renderer |
| RPG Maker / Wolf RPG Editor / Godot | RGSS、RPG_RT、PCK、TranslationServer、Theme 或 FontFile | [现代引擎路线](../local-library/engine-localization.md) 与 [补充路线](supplemental/README.md) | 事件文本到消息窗口、Theme、FontFile 或自绘控件 | Marshal、事件数据、PCK、CSV/PO 和资源导入状态 | 引擎版本、导出模板、运行时 DLL 和字体缓存 |
| 仅有格式工具线索 | 读取器、抽取器、翻译器或 GARbro 标签 | [资源候选目录](../resource-candidates/README.md) 和 [格式矩阵](../implementation-notes/vntranslationtools-matrix.md) | 回到目标 EXE/DLL 的实际文件读取和显示调用 | 魔数、字段、压缩、解密、写回和长度候选 | 只能形成输入候选，不能形成运行时兼容结论 |

## 证据等级

| 等级 | 需要的材料 | 可以写出的结论 |
|---|---|---|
| 资源候选 | 魔数、格式表、读取器或工具 README | 目标输入的候选结构和离线处理步骤 |
| 源码路线 | 固定提交、符号、函数体或补丁源码 | 对应版本存在的 decoder、字符表、字体或绘制实现 |
| 运行时观察 | 目标 EXE/DLL 的参数、缓冲区和调用栈 | 当前构建已经观察到的局部运行行为 |
| 版本验证 | 目标文件 SHA-256、完整调用链和游戏回归 | 指定构建的可复验适配路线 |
| 候选复用 | 不同作品或版本分别完成版本验证 | 有条件的同运行时复用起点 |

## 写入自动迭代前的门槛

只有“版本验证”级材料才能进入 [实战经验自动迭代](../iteration/README.md)。引擎名、工具支持、脚本导出、资源写回或单句显示分别保存为调查资料，不能单独生成运行时路线适配记录。
