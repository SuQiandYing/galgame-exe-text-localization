# ONScripter-EN 与 NScripter 格式兼容

## 证据范围

固定源码 Galladite27/ONScripter-EN，提交 3854ae86c19337991722059d2bed07cbcc847f6f。它是 ONScripter-EN 的公开实现，不是所有 NScripter 原版 EXE 的源码。README 把 UTF-8 模式称为实验性功能，且指定以 0.utf、0.utf.txt 或 pscript.dat 文件名启用。这里没有 GBK 编码枚举。

## 文本和布局路径

- Encoding.h 定义 CP932 和 UTF-8 两种 script encoding。Encoding.cpp 按模式读字符并解码为 UTF-16。
- ONScripterLabel_text.cpp 包含 UTF-8 字符长度 helper，并在多处根据 CP932／UTF-8 模式调整文本分支和布局。第 1775 行附近明确把 UTF-8 模式下的 len 解释为像素宽度。这说明编码、字节数和绘制宽度逻辑要一起审查。
- FontInfo.cpp 在换行、字符宽和方向模式路径分支。ONScripterLabel_command.cpp 里还有独立命令路径，不能只修改主对话循环。
- DirectReader.cpp 的 Shift-JIS 到 UTF-8 转换涉及文件名适配。文件路径编码与脚本文本编码是不同问题。

## 改造该实现的步骤

1. 先用上游 README 的指定文件名和有效 UTF-8 样本验证目标构建进入 UTF-8 模式。只改后缀不代表脚本解释、图片、存档和插件路径已完整支持。
2. 若要加入 GBK，新增明确 encoding enum 和严格解码到内部 UTF-16 路径。再搜索所有 getEncoding() 分支、字符边界函数、命令解析、字体测量、历史记录和文件名处理，确保 GBK byte pair 不被当成 Shift-JIS pair。
3. 审查控制语法分隔符、宏、引号、名字代入和 Ruby 标记。某些控制语法按 ASCII 字节工作，有些按编码后的字节长度工作，修改器要保留原语法边界。
4. 补充针对 UTF-8 continuation bytes 和 GBK trail bytes 的边界测试。检查多字节字符前后的 token、行首换页、快速显示和逐字效果。
5. 不把 ONScripter-EN 的行为直接归给任意 NScripter 游戏。确定商业原版版本、运行时文件和对应引擎 fork 后再作具体补丁结论。

源码定位由 [README UTF-8 章节](https://github.com/Galladite27/ONScripter-EN/blob/3854ae86c19337991722059d2bed07cbcc847f6f/README.md#L113-L120)、[Encoding.h](https://github.com/Galladite27/ONScripter-EN/blob/3854ae86c19337991722059d2bed07cbcc847f6f/Encoding.h#L27-L32)、[Encoding.cpp](https://github.com/Galladite27/ONScripter-EN/blob/3854ae86c19337991722059d2bed07cbcc847f6f/Encoding.cpp#L29-L105) 和 [文本布局路径](https://github.com/Galladite27/ONScripter-EN/blob/3854ae86c19337991722059d2bed07cbcc847f6f/ONScripterLabel_text.cpp#L1898-L1915) 核验。
