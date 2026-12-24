# 上游实现与源码路线

本地实现笔记收录公开引擎源码、重实现和社区移植案例。它们用于建立调用链对照和术语表，使用时固定提交、目标项目和运行时版本。

## 解码与字符串

KiriKiri Z、ONScripter-EN 和 NScripter2 展示公开实现中的脚本读取、编码分支、UTF-16 表示、文本标签和字体调用。Ethornell、CMVS/CVNS、RealLive、SiglusEngine 与 NeXAS 的重实现记录各自的配置入口和脚本对象。OpenHSP 与 XSystem4 说明脚本指令、字符串和字体调用在公开实现中的组织方式。

对照这些项目时，先列出输入字节、解码器、内部字符串类型、控制码和长度单位。源码中使用 std::string、宽字符串或自定义缓冲区时，再跟到实际的字符迭代和布局函数。项目源码行为可以帮助定位目标 EXE 的候选路径，目标 EXE 仍需单独验证。

## 字体与布局

YU-RIS、LiveMaker、CatSystem2 和 Softpal 的本地笔记覆盖 JIS/CP932 字体替换、UTF-8 迁移、字体资产、布局字段和字符 fallback。CatSystem2 的移植案例将 STRING、LOGSTRING、NVSTRING 与带 8 的 UTF-8 对象分开，并要求按实际脚本对象确认消息、姓名、历史和选项路径。

字体路径需要同时记录字符索引、atlas、font asset、advance、换行和裁切。源代码中存在中文字体配置时，仍要验证目标字形是否被索引和渲染。

## 社区补丁与重实现的使用边界

社区补丁、文字捕获器、格式读取器和重实现分别提供不同层的证据。固定提交源码可以确认文件名、常量、函数和接线。资源读取器可以确认归档和脚本候选。文字捕获器可以确认捕获点。重实现可以确认该项目自己的 decoder 和布局。目标商业 EXE 的运行轨迹需要独立取得。

完整页面位于 [implementation-notes](../implementation-notes/README.md)。固定提交内容和归档元数据位于 [外部资料本地来源索引](source-index.md)。
