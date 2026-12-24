# Windows 文本运行时与字形路径

## 先固定字符串表示

一个 Galgame 文本从资源字节到屏幕像素通常经过资源读取、脚本解析、解码、内部字符串、字符迭代、测宽、换行、字体查询、字形生成和绘制。每一层都可能改变数据表示。调查时为同一条台词记录输入字节、解码结果、内部长度、测宽输入和绘制参数，才能判断乱码、缺字和截断分别发生在哪里。

CP932、GBK 和 UTF-8 的长度规则不同。CP932 和 GBK 使用多字节字符边界，UTF-8 使用首字节与 continuation byte 规则。Windows API 的 MultiByteToWideChar 把指定代码页的字节转成 UTF-16，WideCharToMultiByte 执行反向转换。调用方提供的字节数、UTF-16 码元数和最终绘制字符数需要分别记录。

Windows 代码页编号来自系统表。常见的 932 对应日文 Shift-JIS 系列，936 对应简体中文代码页，65001 对应 UTF-8。代码页参数只对调用它的转换边界生效，文件名、脚本文本、错误提示和绘制文本可能分别使用不同路径。[外部资料本地来源索引](source-index.md)

## A/W API 与测宽

GDI 的 TextOutA、ExtTextOutA、GetTextExtentPoint32A 和 GetGlyphOutlineA 接收窄字节输入。对应的 W 版本接收 UTF-16。把某一个 A API 改成 W API 时，需要同时满足缓冲区表示、字符数单位、字体对象和调用方 ABI 的契约。只修改函数名或全局代码页参数无法推出后续布局已经改成 Unicode。

DrawTextW 使用 UTF-16 缓冲区和显式字符数参与布局。DirectWrite 的文本布局对象保存字符串、格式和命中测试信息，测宽、换行和绘制由同一个 Unicode 表示继续传递。调查时需要确认程序最终使用 GDI、DirectWrite、SDL、FreeType、Direct3D 字库图集或自定义 renderer。[本地存档中的 Microsoft API 文档](source-index.md)

## 字体和字形

LOGFONTA.lfCharSet 会影响 GDI 字体选择和枚举条件。修改 charset 可能让程序选择中文字体，但它不会替换脚本 decoder，也不会扩展自绘字库的字符索引。GetGlyphOutlineA 前的字符分类、字体映射和实际绘制输入要单独跟踪。

自定义 XTX 或类似纹理字库时，调查 magic、版本、宽高、对齐尺寸、偏移、像素格式、字符索引和上传路径。图集能显示中文只说明 glyph 层包含目标字形。脚本编码、字符到索引的映射、advance、换行和裁切仍需独立测量。已有文章提供了 font48.xtx、GRAY4 数据和 Direct3D9 跟踪的调查思路，本地案例把它限定到原作者的示例构建。[运行时教程摘录](../tutorials/yurisizuku-reverse-series.md)

## 运行时追踪

对闭源 EXE，先用原文台词建立可重复触发点，再在文本首次进入内存时记录返回地址、缓冲区、长度和资源文件偏移。随后沿着显示路径确认姓名、正文、选项、历史和控制码是否共享同一个 decoder。动态 hook 需要验证调用约定、寄存器保存、栈布局、字符串生命周期和译文缓冲区容量。

文件 I/O hook 可以帮助区分归档目录读取和脚本内容读取。Majiro v3 的公开教程通过静态链接的 fopen、fread、MJO 解密缓冲和显示调用点建立这种关联。文章中的 VA、结构偏移和调用约定绑定到示例构建，复现时从 PE 映像基址、机器码上下文和数据交叉引用重新定位。[运行时教程摘录](../tutorials/yurisizuku-reverse-series.md)

## 验收矩阵

用同一个目标版本测试下面的样本。

- 原始 CP932 日文、ASCII、控制码和零终止。
- 短中文、长中文、GBK 双字节尾字节碰巧等于标点的文本。
- UTF-8 三字节和四字节字符、无效 UTF-8 和不可表示字符。
- 姓名、正文、选项、历史、快速跳过、自动播放、Ruby 和存档重载。
- 常用简体字、扩展字、缺字回退、长行、自动换行、裁切和窗口切换。

每个失败结果都记录最后一个成功边界。例如脚本已读入而测宽仍按 CP932 步进，或 Unicode 已正确而字体 atlas 没有中文字形。Windows API 的可运行样例见 [examples/README.md](../../examples/README.md)。
