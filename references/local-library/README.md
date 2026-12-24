# 本地资料库

本地资料用于支持 EXE/DLL 文本运行时的调查。主题文档先给出可执行的判断方法，来源卡片提供对应网站或固定提交的可读证据、原始网址和内容校验信息。

先读[任务边界与交付判定](../scope-boundary.md)，再按当前故障进入运行时核心。资源工具和引擎路线属于按需资料。

默认阅读从具体故障开始。先判断乱码、截断、测宽、字形或绘制在哪一层，再打开对应主题和目标版本案例。

## 资料分流

| 资料层 | 进入条件 | 解决的问题 |
|---|---|---|
| 运行时核心 | 一直进入 | decoder、字符边界、长度、测宽、字形和绘制 |
| 运行时案例与实现 | 已经有目标模块、API、字符串对象或调用线索 | 选择断点、核对版本行为和设计回归 |
| 项目路线 | 目标调用已经指向某个项目或托管运行时 | 补充项目级字符串、字体和布局信息 |
| 资源输入 | 目标程序实际读取的文件或数据边界仍然不清楚 | 准备输入样本、确认归档结构和重建步骤 |

网站来源卡片属于证据存档。主题文档只提取会改变调查动作的信息，日常工作从主题文档和运行时案例开始。来源卡片不构成默认阅读目录，只有需要核对出处、版本或原文事实时才打开。

## 阅读路径

1. [Windows 文本运行时](windows-text-runtime.md)汇总编码、字符串表示、长度单位、字体和绘制边界。
2. [运行时案例总览](runtime-casebook.md)按 decoder、字符表、字体／glyph 和资源流等证据层筛选案例。
3. [运行时补丁案例](../runtime-cases/README.md)记录具体作品或构建的代码路径、补丁活动状态和失败边界。
4. [上游实现与源码路线](upstream-implementations.md)和[实现笔记](../implementation-notes/README.md)用于比较对应版本的公开实现。
5. [项目型运行时路线](../engine-routes/README.md)只在目标 EXE/DLL 或实际托管运行时已经指向对应项目时打开。
6. [资源工具与工作流](tooling-and-format-workflow.md)及[格式矩阵](../implementation-notes/vntranslationtools-matrix.md)用于确认目标程序实际读取的输入。
7. [来源索引](source-index.md)可按网站、固定提交或主题找到本地资料卡片。
8. [运行时观察库](../iteration/observations/README.md)用于记录失败、阻断和未完成路径，供下一轮 review 读取。

## 资料内容

本地资料收录 Windows 编码 API、文本边界和测量文档、公开源码、第三方工具、社区补丁与教程。每份来源卡片标明来源类别、版本范围、提取状态和本地引用。

官方文档说明其 API 或项目接口。公开实现和重实现说明对应提交。工具 README 说明工具接受的格式与操作。运行时补丁源码说明特定作品或构建中的代码行为。目标商业 EXE 的结论以准确文件指纹、实际调用轨迹和游戏回归为依据。

当前来源清单有 205 个去重网址，全部来源留有可读本地资料卡片。格式标签索引和运行时适配案例分开统计。

网页侧栏、脚本、样式和原始 HTML 不进入本地资料层。来源网址、抓取时间、正文摘要、引用关系和内容校验记录在 source-notes 与 sources/source-records.json 中。

## 维护命令

完整刷新已有来源并重建索引

    python -B scripts/refresh_local_library.py --workers 8 --refresh

只整理当前文档引用的来源并检查项目

    python -B scripts/archive_sources.py archive
    python -B scripts/build_local_library.py
    python -B scripts/build_catalog.py build
    python -B scripts/verify_project.py

来源刷新会保留已经保存的本地内容，并在来源不可访问时更新来源状态。读取本地资料不依赖来源网站当前在线。

最近一次逐网址检查结果写入来源刷新报告 reports/source-refresh-report.json。报告中的 stale-local 表示本地卡片仍可用但本次检查失败，unavailable 表示当前没有成功读取内容。

