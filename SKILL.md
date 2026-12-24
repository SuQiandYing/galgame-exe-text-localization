---
name: galgame-exe-text-localization
description: 定位并修正 Windows Galgame EXE/DLL 的文本运行时问题。适用于代码页或 decoder 错误、中文乱码与截断、字符计数、测宽、字形和绘制异常。遇到输入文件字节来源不明时，才补查资源读取路径。
---

# Galgame EXE/DLL 文本运行时兼容

这个 Skill 处理游戏程序怎样解释并显示译文字节。实际修改点可能是 EXE/DLL 中的代码页参数、decoder、字符步进、长度计算、测宽或绘制调用。EXE 文件没有一个能统一切换所有文本的编码选项，补丁必须落在目标版本中已经确认的运行时代码。

文本从翻译结果和资源文件进入程序，再经过 decoder、字符处理、测宽、字体和绘制。资源抽取回答文本或字节来自哪里，运行时调查回答程序如何处理这些字节。先定位显示故障出现的第一处边界，缺少输入证据时再接入资源调查。

## 默认处理流程

1. 固定游戏版本、启动链、实际加载的 EXE/DLL、架构和 SHA-256，保存可重复触发的故障现象。
2. 核对同一条译文的源字节和目标程序收到的字节，记录预期编码。这样可以先区分输入文本或文件的问题与程序处理问题。
3. 从实际测宽或绘制调用向上追踪目标 EXE/DLL 的字符串、字符步进和 decoder，找到第一个错误边界。
4. 记录输入字节数、内部表示、字符计数、控制码、测量宽度和绘制计数，在已证实的最早错误处实施补丁。
5. 回归不同文本界面、混排、长文本、控制码、换页和缺字情况，保存目标文件差分及可复验结果。
6. 真实游戏回归通过后，再把带文件指纹和证据哈希的经验提交到自动迭代库。

## 按需打开资料

- 初次使用时读[任务边界](references/scope-boundary.md)和[运行时核心](references/runtime-core/README.md)。
- 乱码、问号或截断时读[编码改动决策](references/exe-encoding-change.md)。
- 调用追踪或 Windows API 分析时读[运行时调查流程](references/ai-investigation-workflow.md)、[调用追踪](references/runtime-branch-tracing.md)或[字符与测量 API](references/runtime-win32-api.md)中当前需要的一页。
- 目标调用已经指向特定引擎或实现时，再选读一篇匹配的[运行时案例](references/runtime-cases/README.md)或[实现笔记](references/implementation-notes/README.md)。项目名、扩展名和工具列表本身不够作为解包或引擎路线的触发依据。
- 只有程序实际读取的文件、原始字节、解密结果或记录边界仍有缺口时，才读[输入来源附录](references/input-layer/README.md)。
- 真实游戏成功后使用[经验自动迭代](references/iteration/README.md)。

**无需通读全部引擎、解包和来源卡片。** 每次围绕目标构建与当前错误边界选择资料。
