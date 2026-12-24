# 原版程序运行时汉化补丁源码案例

这些案例来自公开的 Galgame 中文化补丁源码或明确记录程序运行时修改的教程。它们不是 GARbro 资源读取器列表。29 篇中，20 篇检查 codepage/decoder/字符表/VM 字符串等程序文本路径，8 篇聚焦流、字体或 glyph 层，1 篇是图片覆盖对照。文本路径案例也包含未活动、未接通、有缺陷或只对固定游戏构建有效的实现，不能计作已验证可用的通用引擎方案。源码/教程审计只能证明材料实际写了什么或作者报告了什么；没有对应商业 EXE 哈希和本项目独立实跑记录时，不证明它能用于另一版本或另一款同引擎作品。

## 证据分类

| 类别 | 本索引数量 | 可用于判断 | 不能据此声称 |
|---|---:|---|---|
| 程序文本路径 | 20 | 指定源码/教程中的 codepage/decoder 参数、VM 字符串替换、内部字符表或文本调用点；逐页核对活动状态、作者报告与缺陷 | 引擎全版本兼容，或未记录商业 EXE 已成功运行 |
| 流/字体/glyph 路径 | 8 | XP3/资源流接合点、字体 charset、字形索引及绘制接口中的对应局部行为；Softpal 个案另检查 `GetGlyphOutlineA` 前的字符判断 | 文本 decoder 已从 CP932 改为 GBK/UTF-8 |
| 图片覆盖对照 | 1 | PNG 等图像在运行时覆盖的路径 | 对话字符串编码或文本渲染已修改 |
| GARbro 格式读取器 | 不计入以上 28 篇 | 归档/资源格式识别与读取线索 | 游戏 EXE 的编码、布局或绘制路径 |

## 按故障边界选案例

先按目标 EXE/DLL 中已经观察到的错误边界选一到两篇案例。案例只提供断点候选和回归项目，不能替代当前构建的调用轨迹。

| 首个错误边界 | 优先案例 | 先核对什么 |
|---|---|---|
| decoder 或 code page | [AdvHD](advhd-v1-v2.md)、[BGI](bgi-game-patch.md)、[CatSystem2](catsystem2-cp936.md)、[G1WIN](g1win-cp936.md)、[NScripter](nscripter-cp936.md)、[ADVPlayer](advplayer-utf8-marker.md) | 转换参数、返回值、共享 caller 和错误字符策略 |
| 字符步进、控制码或长度 | [Favorite](favorite-offset-table.md)、[Malie](malie-wide-vm-strings.md)、[LiveMaker](livemaker-aikimi.md)、[YU-RIS](yuris-table-and-font.md)、[AZ System](azsystem-lamune.md) | lead/trail、UTF-8 continuation、NUL、token 和每个长度消费者 |
| 输入缓冲区或显示前替换 | [Hibiki/Yane](hibiki-utf8.md)、[Favorite](favorite-offset-table.md)、[Majiro](majiro-winterpolaris.md)、[ExHIBIT](exhibit-runtime-patch.md) | 替换结果是否真正写入显示缓冲区，调用点是否安装并执行 |
| 字体、glyph 或 advance | [ACPX](acpx-font-only.md)、[rUGP](rugp-glyph-index-hook.md)、[QLIE](qlie-font-and-codepage.md)、[CRIWARE](criware-iwaihime-font.md)、[Softpal](softpal-pal-font-and-boundary.md) | 字体选择、fallback、glyph 索引、advance、缓存键和绘制参数 |
| 资源流或解密后文本对象 | [KiriKiri Z](kirikiriz-hxv4-stream-font.md)、[Entis GLS](entisgls-decrypt-font.md)、[LiveMaker](livemaker-aikimi.md) | 返回缓冲区、解密结果、覆盖顺序和它进入 decoder 的位置 |
| 图片文字覆盖 | [SystemNNN](systemnnn-image-overlay.md) | 覆盖的是图像像素还是字符串路径，不能把图片方案当作编码补丁 |

案例页没有对应当前目标构建的调用证据时，回到 [运行时核心](../runtime-core/README.md)。

## 案例

- [AdvHD v1/v2](advhd-v1-v2.md)：代码页配置、ANSI/Unicode 转换、字体 charset 与字形映射。
- [BGI 单游戏补丁](bgi-game-patch.md)：版本内 call-site、CP_UTF8 参数修补、字体重定向，另分清图片覆盖 hook。
- [CatSystem2 旧补丁](catsystem2-cp936.md)：将一次 API 的 CP932 参数改成 CP936，并核验共享辅助函数是否实际接入。
- [Favorite 指令串替换](favorite-offset-table.md)：脚本缓冲区偏移表、运行时指针替换、UTF-16LE 翻译表转 CP936。
- [Hibiki/Yane 单游戏 UTF-8 hook](hibiki-utf8.md)：对转换 API 做进程级改参，按资源路径特征保留 CP932。
- [G1WIN 单游戏 CP936 补丁](g1win-cp936.md)：替换转换代码页、字符判断、字体与内部 DrawText 调用。
- [ACPX 字体 charset 案例](acpx-font-only.md)：只修改字体 charset，TextOutA 转 TextOutW 的代码处于注释状态。
- [SystemNNN 图片覆盖 hook](systemnnn-image-overlay.md)：以 PNG 覆盖运行时解出的图片像素，不是文本编码补丁。
- [Majiro GBK 字符分类表](majiro-codepage-table.md)：替换内嵌 SJIS 分类表及若干立即数字节。
- [Majiro Winter Polaris 动态替换实验](majiro-winterpolaris.md)：按 MJO 脚本地址查找翻译并尝试转 GB2312；源码没有把翻译节点写入显示缓冲区，绘图 hook 也未见安装。
- [DxLib CP936 到 UTF-16](dxlib-gbk-to-utf16.md)：改内部字体 codepage 并以自定义表转换，记录 GBK 分类范围问题和未挂接函数。
- [ADVPlayer `^8` UTF-8 通道](advplayer-utf8-marker.md)：版本 1.9 的脚本偏移翻译和按标记切换 UTF-8 的活动转换 API hook。
- [Malie VM 宽字符串替换](malie-wide-vm-strings.md)：控制 token 解析、宽字符串脚本表/偏移映射和运行时替换。
- [rUGP glyph 索引 hook](rugp-glyph-index-hook.md)：GDI font charset 与 `GetGlyphOutlineA` 字形映射，不是 decoder patch。
- [SystemC 字体与标题 hook](systemc-font-and-title.md)：项目导入 GBK decoder，但活动 hook 没有接入该代码路径。
- [NScripter CP936 默认码页](nscripter-cp936.md)：只把 codepage 0 解析成 CP936，并改字体 API。
- [QLIE 字体与码页路径](qlie-font-and-codepage.md)：活动字体 hook 与注释掉的 UTF-8 hook 分开，记录比较运算 typo 和 return 后不可达路径。
- [ExHIBIT 单游戏补丁](exhibit-runtime-patch.md)：分开描述代码页透传/字体 hook 与另一项目的 CRT codepage、引擎调用点。
- [LiveMaker aikimi.exe](livemaker-aikimi.md)：Lead-byte codepage、两处固定字符串以及对松散文件覆盖代码的接线复核。
- [YU-RIS 表与字体](yuris-table-and-font.md)：扫描并替换内嵌表，再改 ANSI 字体参数。
- [KiriKiri 单游戏 SDHime patch](kirikiri-sdhime-cp936.md)：Cp936 API hook 和 XP3 patch 路径重定向。
- [KiriKiri Z HXv4 流与字体 hook](kirikiriz-hxv4-stream-font.md)：XP3 虚拟流重定向、charset/font hook 与签名加载路径，未改通用文本 decoder。
- [Entis GLS 解密后配置与 glyph hook](entisgls-decrypt-font.md)：解密缓冲区内置 XML、松散资源/归档覆盖与特定 glyph 映射。
- [AZ System Lamune v1.0](azsystem-lamune.md)：检查多个引擎内部 multibyte 判定和显示路径。
- [CRIWARE 祝姫字体 hook](criware-iwaihime-font.md)：补字体和 glyph API，未改 codepage decoder。
- [Softpal PAL 字体与字符边界个案](softpal-pal-font-and-boundary.md)：分别核查 MAJOKOI 的运行时文本替换/字体分支和另一个 Softpal ADV System 游戏的 GDI 字形前置范围判断；源码与文章的版本边界不同。
- [ShiinaRio v2.50《拔作岛2》运行时 GBK 个案](shiina-rio-nukitashi2.md)：记录主 EXE 与 `start.scn` 两处 CP932 边界、GBK 文本替换、标点和 Ruby 分支；结果为教程作者报告。
- [Silky's / GSIWin Akeiro 补丁源码](silky-gsiwin-akeiro.md)：检查活动 DBCS、脚本、静态字符串、字体、资源路由和 API hook。
- [Majiro AISURUZUMA 字体与窄字节补丁](majiro-aisuruzuma.md)：检查固定标点常量、字体和注册表/消息框 W API wrapper，不把它提升为完整 decoder 改码。

## 证据类型

| 类型 | 可以证明什么 | 不能证明什么 |
|---|---|---|
| 固定版本补丁源码 | 公开补丁的具体 hook 点、参数或数据结构假设 | 目标 EXE 哈希、未记录版本和当前环境的成功运行 |
| 上游或重实现源码 | 该源码版本自己的解码、字符串和排版路径 | 闭源原版 EXE 与之等价 |
| 文本捕获 hook 或资源读取器 | 对话抓取点、脚本/归档结构候选 | 原版程序用哪个 code page、长度单位或 renderer |
| 本地 Windows harness | Windows API 和示例 EXE 的可观察行为 | 商业游戏已受支持 |

目前有 29 篇独立的补丁源码/运行时教程审计案例，其中 25 条路由记录连接到 22 个 GARbro 资源标签。重复的 KiriKiri 与 Majiro 标签各自指向独立版本/作品个案。ADVPlayer 和 SystemC 等无精确 GARbro runtime 标签的案例没有强行挂到其它发行商页面。ShiinaRio 的 GBK/Ruby 结果来自作者教程报告，Silky/GSIWin 与 Majiro 新增项来自固定提交代码，三者均没有本项目独立运行原版商业 EXE 的证据。GARbro 名称字段、MeguLit 线索或资源读取器不能替代程序补丁证据，更不能替代目标 EXE 的独立实测。

