# YuriSizuku Galgame 逆向系列中的运行时本地化要点

## 资料范围

这是对公开文章的运行时内容摘录和证据分层。文章描述的是作者在特定游戏和构建上的分析过程，示例地址和条件不能直接作为其它 EXE 的补丁地址。文章涉及系统字库、代码页转换、字符边界、自定义图集和 Majiro v3 动态替换。

## 系统字库与代码页

文章将 `char*`/`LPSTR` 与 `wchar_t*`/`LPWSTR` 分开，并以 `MultiByteToWideChar`、`WideCharToMultiByte` 作为不同窄字节编码之间的 UTF-16 中间层。文章示例用显式 code page 追踪 CP932、CP936 和 UTF-8 路径，也指出文件名 API 的代码页问题可能与对话文本不同。

文章观察到日文游戏常在 `CreateFontIndirectA` 前配置 `LOGFONTA.lfCharSet`，并在字体枚举回调中按 `LOGFONT` 的 `lfCharSet` 过滤字体。常见个案将日文 charset 改成中文 charset，但这只改变字体映射和枚举条件，不会修改脚本解码器、字符串长度或绘制调用。微软文档也说明 `EnumFontFamiliesEx` 会根据 `LOGFONT.lfCharSet` 和 `lfFaceName` 枚举字体，应该将这一步与目标程序自己的字符分类分开验证。

文章还给出一个 `MultiByteToWideChar` hook 作为观察工具，将调用参数中的 code page 打印出来。将参数改成 932 只是文章示例中的某个调试动作。真正的译文路线要先确定调用属于文件路径、脚本读取、控制语法还是文字绘制，不能对整个进程的所有调用统一改码。

## 自定义字库

自定义字库文章以 `font48.xtx` 为例，先从 magic、类型、宽高、对齐尺寸、偏移和数据区确定文件字段，再跟踪 Direct3D9/`ID3DXFont` 或纹理装载路径。示例将字库解释为 48×48 字符、GRAY4 强度数据和固定 block 排列，并用 `xtx_font.py` 把图集解码成 PNG，再从灰度图重建 XTX。

它提出两条替换路线。若程序按固定 CP932 位置计算字符图集，可以把简体字按映射放进日文编码位置，继续使用原有字符索引。若程序有 fontmap，则可以改映射表。两条路线都需要实测程序的字符索引、图集尺寸、纹理上传、采样坐标、字形宽度和换行逻辑。图集替换成功只证明 glyph 层可用，不能证明脚本文本已经改成 UTF-8 或 GBK。

## Majiro v3 动态路径

动态分析文章把目标拆成三个可观测边界。第一步从静态链接的 `fopen`/`fread` 或等效文件 I/O 入口记录归档名、读取 offset、长度和返回地址。第二步从 MJO 载入函数返回的结构体取得解密后的脚本缓冲区、大小和脚本名称。第三步在显示前调用点将当前 MJO 内文本位置与译文索引对应起来。

文章示例中，`scenario.arc` 读取与 `MJO` 读取由不同返回地址区分，解密后的 MJO 缓冲用于静态和动态 dump。显示 hook 依赖当前文本指针和 MJO 内位置差，替换前要保留控制 token、姓名/正文分支和 NUL 终止。文章明确提醒脚本索引、字符长度和控制字符必须同步，动态注入也有调用约定与兼容性风险。

文章的 C/DLL 示例将 UTF-8 翻译文件转成 GB2312 字节再写入目标缓冲区，并把 `CreateFontIndirectA` 的字体设置纳入同一补丁。该写法适用于目标程序仍使用窄字节绘制且缓冲区容量足够的假设。若目标进入 UTF-16、DirectWrite 或自绘 atlas，应该沿新的表示继续追踪，而不是保留 GB2312 写回。

## 使用这些资料时的核验清单

- 给每个目标 EXE/DLL 记录 SHA-256、PE 位数、模块基址和实际加载模块。
- 在 `MultiByteToWideChar`、`WideCharToMultiByte`、A/W GDI API、`GetGlyphOutlineA/W`、DirectWrite layout 或自绘纹理上传点记录调用栈、输入指针、显式长度、code page、返回长度和错误码。
- 对每个字符同时记录源字节数、CP932/CP936/UTF-8 解码结果、UTF-16 code unit 数、字符步进结果、测量像素和最终 glyph。
- 用日文原文、ASCII 控制标记、GBK 尾字节为 `0x40`、`0x5C`、`0x7E`、UTF-8 continuation byte、换行、Ruby、姓名、历史和快速跳过做回归。
- 文章中的固定地址只作为搜索上下文。用当前版本的调用指令、交叉引用和动态断点重新定位，不直接套用 VA。

## 来源

- [系统字库与文字编码](https://blog.schnee.moe/posts/GalgameReverse2/)
- [自定义字库分析](https://blog.schnee.moe/posts/GalgameReverse3/)
- [Majiro v3 动态汉化分析](https://blog.schnee.moe/posts/GalgameReverse6/)
- [GalgameReverse 仓库固定提交](https://github.com/YuriSizuku/GalgameReverse/tree/f464b803ae344b7e09a429786977e0ff10a19be2)
- [Microsoft LOGFONTA](https://learn.microsoft.com/en-us/windows/win32/api/wingdi/ns-wingdi-logfonta)
- [Microsoft EnumFontFamiliesEx](https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-enumfontfamiliesexa)
