# 目标 EXE 的运行时文字调用追踪

这份流程用于在指定日文游戏版本上追踪“文本从哪里进来、在哪里解码、怎样计算长度、最终由谁画出”。它面向二进制运行时分析。归档读写器、文本导出器和翻译表只能帮助找出候选输入文件。

## 固定可复验目标

记录 EXE 与实际加载 DLL 的 SHA-256、PE machine、映像位数、文件版本资源、模块基址、启动器和启动参数；另外记录 Windows 构建号、GetACP() 和 GetThreadLocale()。ACP 和 locale 是环境记录项，单独不能证明引擎采用该代码页。每轮用原始日文和已知译文复现同一场景、同一台词框。

## 从静态入口提出断点候选

先读 PE import table、delay-load imports、字符串资源、manifest 和相关模块。关注实际可能存在的边界，例如：

- 解码或编码：MultiByteToWideChar、WideCharToMultiByte、iconv、引擎 decoder 和可识别的私有转换表。
- 绘制：GDI TextOutA/W、ExtTextOutA/W、DrawTextA/W、GDI+ 字符串绘制、DirectWrite 布局/绘制、FreeType/SDL_ttf 或引擎自有 rasterizer。
- 测宽：GetTextExtentPoint32A/W、GetTabbedTextExtentA/W、DrawTextA/W 布局度量、DirectWrite IDWriteTextLayout，以及私有的 glyph advance 表。
- 字形：GetGlyphOutlineA/W、GDI font selection、DirectWrite font fallback、字体文件查询或 atlas 查表。

静态 import 只能说明二进制可能访问某接口。延迟加载、GetProcAddress、静态链接、COM vtable、引擎内部解码器和自绘都可能绕过初始 import 清单。导入表没有 TextOutA 时也不能推断程序不显示文本。

## 动态追踪同一条可见台词

1. 在调试器中对已加载的转换、测宽、绘制候选设断点。把进程、模块和场景绑定到准确哈希，记录断点调用栈与返回地址的 module+RVA。
2. 每次命中保存调用模块、线程、原始文本指针、调用方长度、缓冲区边界和内容的十六进制。对 MultiByteToWideChar 额外保存显式代码页和 flags，对 WideCharToMultiByte 保存输出长度与 default-character 结果。
3. 同时观察文本第一次出现、再次逐字显示、翻页重绘、名字框、选项和历史记录。沿相同文本缓冲区逐帧比对指针与内容，区分故事脚本读取、内部复制、layout 缓冲和最终绘制缓冲。
4. 字符数据脱离任何可能改变 UI 的调试钩子以后再读取。对 TextOutA 这类显式字符计数 API，按计数读取，不能用 strlen 越过对象边界；对 DrawTextA 等 sentinel count，记录调用标志与有界 NUL 终止规则。
5. 如果绘图调用已经收到 UTF-16，不要由此推断输入脚本是 UTF-8。继续向上追踪窄字节 decoder 与字符串构造处。反过来，如果绘图入口接收窄字节，也要继续看是 CP932、GBK、UTF-8 还是代码点 tunnel。

以一次过程记录出每一站的不同长度单位：输入字节、当前 code page 字符数、UTF-16 code unit 数、Unicode code point 数、像素 advance。地址和长度相同不构成两个表示相同的证据。

## 验证字符边界与 decoder

先保存原文基线，再用短而有区分度的离线样本验证受支持的输入接口：

- 原始日文假名、日文汉字和 ASCII token。
- CP936/GBK 简体文本，例如“简体中文”。
- UTF-8 中文文本，另加 BMP 外码点测试 surrogate pair 的内部处理。
- 以 ASCII 命令或绘制 token 包住中文的混排文本，例如 #colour 加中文，再接换行或 ruby 控制项。
- 无效 UTF-8、被截断的 GBK 双字节字符、非法 CP932 序列，以及实际脚本允许的空字符串、NUL 与嵌入 NUL 情形。

从调用轨迹确认每条输入到底走显式 932/936/65001 解码、宽字符对象、可逆 tunnel，还是引擎私有表。对私有表以成功解码并可逆回编码的字节样本判定，不凭一个汉字的视觉结果猜 code page。先排除文件名、用户界面 locale 和音频元数据等旁路字段。

若目标显示调用从未命中 GDI/DirectWrite，沿文本 buffer 写入处设读/写断点，再跟进脚本 VM 的 decode、tokenize、character iterator、measure、glyph lookup 与 rasterize。搜不到 Windows API 只是“这个候选没有使用”的结果，不是“运行时没有文字”的结果。D3D/OpenGL 最后通常显示的是纹理图块或顶点，需在字形 atlas 生成之前找到字符和 advance，而不是修改最终像素提交。

## 把测量与绘制配对

为绘制调用保存并逐项比较字体对象/handle、字体 family、size、weight、text pointer、计数、clip rectangle 和 flag。找到对应的 layout/extent 调用，确认它消费的是同一份转换结果、相同字符表示和相容的单位。单条文本在姓名、对话、选项和历史中可有不同字体或换行 caller，分别验证。

如果准备把窄 API 改成宽 API，不能只把 TextOutA 的调用地址换成 TextOutW。两者的参数中同一地址分别被解释为 8-bit 和 UTF-16 数据，字符计数也因此不同。需要在经过验证的边界严格 decode 到拥有明确寿命的 UTF-16 缓冲区，把长度更新为 UTF-16 code units，并使相应测宽和裁切调用走一致数据。保留原本异步绘制所需的对象寿命，处理无法解码与无法分配错误。

## 选择实际改动边界

| 已验证的路径 | 优先改点 | 必须同步确认 |
| --- | --- | --- |
| 脚本已是可替换的宽字符或 UTF-8 资源，runtime 支持该版本的对象类型 | 该版本的本地化层或 script object | token、历史、姓名、选择、font fallback、line length |
| 原始 CP932 脚本固定不变，字符槽位由映射字体承载 | 经过占用扫描验证的代码点与 glyph map | collision、byte boundary、字体 advance、行距、字体缓存 |
| 目标 EXE 自己把文本解码为 CP932/932 表并按窄字节测宽 | 该 decoder 与配对的 length/layout 边界 | 版本 hash、调用约定、缓冲区 owner、所有 decoder caller、legacy 日文 |
| Runtime 执行 GBK/UTF-8 解码但使用旧 CP932 字符步进 | 字符迭代器、控制码 lexer 和全套测宽/绘制入口 | lead/trail/continuation 边界、Ruby、逐字动画、文本框、history |
| 文本转换正常，但中文字形未被私有 atlas 或字库表收录 | glyph/font atlas build 或资源映射 | codepoint→glyph map、advance、baseline、cache key、每个显示 surface |

若只有本地 Windows API harness 测试，不写成游戏 runtime 已支持。若只有实际场景的正常对话成功，报告范围也仅限于这个文件哈希、语言路径和界面，不推广到该品牌的其它作品或其它年份 build。

## 版本补丁的最低验收

- 预设版本 hash 不匹配时补丁拒绝运行。ASLR 变化后用模块/RVA 与指令上下文重新定位，不凭载入基址猜绝对地址。
- 进程调用时保存原始和译文字节、decoder 结果、所有长度单位、字体与配对的测宽/绘制 caller。
- 两种独立重启下复现同一台词，验收原文、中文、异常输入、长文本和多行排版。
- 检查名称、选项、历史/读档、快速显示、回忆、自动播放、Ruby 和退出/重载。失败日志标明实际最后一个通过的函数边界。
- 交付原件/补丁哈希、适用版本、变更 diff、回滚步骤、可重播场景和截图。与目标游戏版本无关的 harness 结果单独报告。

## API 边界参考

逐项对照 GDI 的 [TextOutA](https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-textouta)、[TextOutW](https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-textoutw)、[ExtTextOutA](https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-exttextouta)、[GetTextExtentPoint32A](https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-gettextextentpoint32a)、[GetGlyphOutlineA](https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-getglyphoutlinea)，再将窄 API 与宽 API 调用方的缓冲区表示和计数单位对应到实际游戏调用。独立确认 [MultiByteToWideChar](https://learn.microsoft.com/en-us/windows/win32/api/stringapiset/nf-stringapiset-multibytetowidechar) 和 [WideCharToMultiByte](https://learn.microsoft.com/en-us/windows/win32/api/stringapiset/nf-stringapiset-widechartomultibyte) 接收的显式 code page 与 flags。DirectWrite 项目检查 [IDWriteTextLayout](https://learn.microsoft.com/en-us/windows/win32/api/dwrite/nn-dwrite-idwritetextlayout) 的 layout/metrics 接口。具体 API 的字符边界和测量参数见 [Windows 字符边界与测量 API 调查笔记](runtime-win32-api.md)。
