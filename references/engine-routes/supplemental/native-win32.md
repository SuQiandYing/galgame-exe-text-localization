# 原生 Win32 自定义引擎

## 确认实际字符入口

固定主 EXE、实际加载 DLL、模块版本、架构和 SHA-256。用 PE import、延迟导入、运行时断点和内存观察建立候选。导入表没有文本 API 时继续检查 GetProcAddress、COM vtable、静态链接、脚本 VM 和自绘 renderer。

## 沿一条台词连起全部边界

对同一条显示文本记录原始字节、decoder 参数、内部表示、字符步进、测宽、字体、glyph lookup 和最终 draw。GDI A/W、DirectWrite、GDI+、SDL、FreeType、D3D atlas 与引擎私有字库的参数单位不同。把字节数、UTF-16 码元数、码点数和像素 advance 分开记录。

若调用 TextOutA 或 GetTextExtentPoint32A，追踪调用线程 ACP、字符串有效范围和配对测宽。若调用 W API，继续向上检查严格转换和内部 token。若使用 atlas，查 codepoint 到 glyph 的映射、atlas 坐标、fallback、advance、baseline 和 cache key。

## 选择补丁和验收

在最早已证实的错误边界修改。窄转宽补丁要同时替换或配对测宽、裁剪、字符选择和绘制，并管理缓冲区寿命与错误返回。机器码补丁绑定输入哈希、模块 RVA、指令上下文、ABI 和回滚文件。

测试日文、ASCII、中文、混排、无效字节、控制码、Ruby、长行、姓名、选项、历史、存档、窗口切换和缺字。可运行的严格转换与 GDI 测宽用例见 [Windows EXE 实验](../../../examples/README.md)。

## 来源

- [Windows 字符边界与测量 API](../../runtime-win32-api.md)
- [运行时调用追踪](../../runtime-branch-tracing.md)
- [Windows API 调查来源](../../local-library/source-index.md)

