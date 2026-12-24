# 按需资料：上游实现源码与具体版本案例笔记

这些页面按源码、工具或案例的实际范围说明其可验证的编码、字符边界、测宽、字体和绘制路径。阅读顺序以 [运行时优先原则](../runtime-first-priority.md) 和[任务边界与交付判定](../scope-boundary.md)为准。目标 EXE/DLL 的运行时调用链负责确认具体结论。每页都应按提交号和目标版本复核。公开项目、社区补丁和 GARbro 读取器分别保留各自证据层级。

## 运行时路线

下面页面优先用于已经观察到 decoder、VM 字符串、字符表、字体、测宽或绘制调用的目标。页面里的源码和补丁点需要回到目标 EXE/DLL 重新确认。

目标 EXE/DLL 已经暴露模块、字符串对象、API 或字形路径后，再选择本目录中的单页。阅读结果要回填到目标版本的 decoder、长度、测宽、字形和绘制记录。

社区补丁源码的实际 hook 点、目标构建和活动接口另见[运行时补丁源码案例](../runtime-cases/README.md)。

- [KiriKiri Z](kirikiriz.md)
- [ONScripter-EN](onscripter-en.md)
- [NScripter2 公开实现的运行时参照](nscripter2.md)
- [CatSystem2 UTF-8 engine transplant case](catsystem2-utf8-transplant.md)
- [LiveMaker legacy CP932 and JIS font substitution](livemaker-cp932-jis-font.md)
- [BGI 与 Ethornell 重实现](ethornell-reimplementation.md)
- [CMVS/CVNS 重实现](cmvs-reimplementation.md)
- [RealLive 与 rlvm](reallive.md)
- [SiglusEngine 重实现](siglus-reimplementation.md)
- [NeXAS 重实现](nexas-reimplementation.md)
- [Hot Soup Processor 与 OpenHSP](openhsp.md)
- [AliceSoft 与 XSystem4](xsystem4.md)
- [YU-RIS 与 yuris-kernel](yuris-kernel.md)
- [Majiro 运行时文字与动态替换路线](majiro-runtime.md)
- [Softpal PAL 运行时文字与字形路线](softpal-runtime.md)
- [ShiinaRio v2.50 运行时文字路线](shiina-rio-runtime.md)
- [Silky's / GSIWin 运行时文本路线](silky-gsiwin-runtime.md)

## 输入来源与工具路线

下面页面主要帮助确认脚本、资源表、归档、格式字段、写回范围或工具行为。使用它们后要回到目标 EXE/DLL 的输入缓冲区和显示调用。

- [VNTools 多引擎脚本与资源路线](vntools-multi-engine.md)
- [VNTranslationTools 多引擎格式矩阵](vntranslationtools-matrix.md)
- [System-NNN 与 DDSystem 工具链路线](systemnnn-tools.md)
- [AI5WIN、AI6WIN、Silky Engine、YaneSDK、EAGLS 与 Musica 工具链路线](ai5-ai6-silky-yane-musica.md)
- [codeX RScript / Liar-soft 工具链路线](codex-rscript-liar-soft.md)
- [Bruns / Belisama 资源与 GDI 文本调查路线](bruns-runtime.md)
- [传统与专用引擎调查路由](legacy-engine-routing.md)

针对具体游戏的 CP936/GBK runtime hook、内部 byte-class table 和绘图补丁见[运行时补丁源码案例索引](../runtime-cases/README.md)。

系统字库、字符边界、自定义纹理字库和 Majiro v3 动态替换的教程摘录见[运行时教程摘录](../tutorials/yurisizuku-reverse-series.md)。教程中的地址与示例只能支持定位思路，不能替代目标版本的原版 EXE 调试。
