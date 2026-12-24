# CP932、GBK、UTF-8 与 Windows 文本 API

## 名称与层次

CP932 是 Windows 日文代码页。Shift_JIS 是相关编码族名称，具体映射不应未经验证就与 CP932 完全等同。GBK 常以 Windows-936 代码页使用。UTF-8 是变长 Unicode 编码。文本内部还可能保存 UTF-16，绘制时最终按像素测量。

以下概念不能互换：文件字节编码、脚本解释器编码、进程活动代码页、显式 MultiByteToWideChar 代码页、内存字符串表示、绘图 API 的 A/W 入口、字体覆盖。

## Windows 转换

用 MultiByteToWideChar 的明确代码页参数把输入解成 UTF-16。UTF-8 输入使用 CP_UTF8 并启用 MB_ERR_INVALID_CHARS。CP932 与 CP936 的行为按目标 Windows 版本实测，避免使用过时的 ACP 默认值。

用 WideCharToMultiByte 的明确目标代码页编码。CP932 或 CP936 编码时传 WC_NO_BEST_FIT_CHARS，并检查 lpUsedDefaultChar。若发生替换或最佳匹配，转换失败并报告字符位置。CP_UTF8 使用 WC_ERR_INVALID_CHARS，不传默认替代字符参数，因为该组合不适用。

转换 API 使用显式缓冲区长度时，返回值是输出元素数。调用者须区分源字节数、UTF-16 code unit 数和目的编码字节数，检查整数上限、终止符容量和错误码。C 字符串的 NUL 终止规则与带显式长度的缓冲区规则不能混用。

## 常见错误

- strlen 返回 UTF-8 字节数，不是字符数。UTF-16 的 wcslen 返回码元数，不一定等于 Unicode 码点数。
- UTF-8 continuation byte 与 CP932／CP936 双字节尾字节都可能被错误地当作字符起点。
- 改了文本长度却没改 allocator、脚本表长度、保存字段、哈希键、剪裁和历史副本，会造成截断或内存越界。
- 把 GBK 字节直接送给 TextOutA 只在该进程 ANSI 代码页确实按 GBK 解释时才成立。把 GBK 字节当 UTF-8 传给 UTF-8 文本 API 也不成立。
- 代码页转换成功不代表字体存在对应字形。替代字符、缺字方框和空白 glyph 是不同故障。

## GDI 和 Unicode

TextOutW、ExtTextOutW、DrawTextW 与 GetTextExtentPoint32W 接收宽字符数据。调用方应传相同 UTF-16 缓冲区与字符单元数到测宽和绘制，避免一个地方算字节，另一个地方算码元。GDI 按选中的字体与系统字体回退生成字形。自绘引擎可能完全不调用这些函数。

应用程序 manifest 的 UTF-8 activeCodePage 选项仅让依赖活动代码页的窄 API 采用 UTF-8，且受 Windows 版本与应用兼容影响。它不会改写 CP932 解析器、文件里的字节、字节长度字段或自绘图集。除非目标版本的每条路径都已证实，不把它当单独补丁。

## 可复现例子

项目 examples 内的 C++ 用例验证 UTF-8、CP932、CP936 的严格编码／解码、不可表示字符和当前机器上 Microsoft YaHei 的 GDI 字形与度量。源代码与运行结果见 [examples/README.md](../examples/README.md)。这些检查不模拟第三方游戏的私有解析器。
