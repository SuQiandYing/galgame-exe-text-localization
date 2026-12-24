# 运行时案例总览

本地案例库包含 29 篇固定提交源码或运行时教程审计。案例按文本路径、字体与字形路径、资源流和图片覆盖分层记录，每篇都保留作品、构建、文件路径和作者报告的范围。

## 文本路径

文本路径案例涉及 CP932、CP936、GBK、UTF-8、UTF-16、VM 字符串、内嵌字符分类表和显示前替换。代表性路线包括 AdvHD 的代码页参数、BGI 的版本内调用点、CatSystem2 的单 API 改参、Favorite 的偏移表、Hibiki/Yane 的资源路径筛选、G1WIN 的字符判断、Majiro 的内嵌表、ADVPlayer 的 ^8 标记、Malie 的宽字符串、NScripter 的默认码页和 ShiinaRio 的两层 CP932 边界。

这些案例共同说明一个调查顺序。先确认文本首次进入运行时的缓冲区，再确认解码参数和字符迭代，接着测量布局和绘制。代码中出现的转换函数、比较常量或字体设置只有在安装表和调用点都接通时才进入活动路径。[运行时补丁案例索引](../runtime-cases/README.md)

## 字体与字形路径

ACPX、rUGP、QLIE、SystemC、CRIWARE、KiriKiri Z、Entis GLS 和 Softpal 案例分别涉及字体 charset、GetGlyphOutlineA、字体图集、解密配置、XP3 流、glyph 索引和字符范围判断。它们适合分析缺字、字体选择、图集索引和绘制入口。将字体层修正结果扩展为脚本文本已经改码，需要额外的 decoder 证据。

KiriKiri Z HXv4 案例把 XP3 虚拟流、签名加载和字体 hook 分开记录。Entis GLS 案例跟踪解密后的 XML 与 glyph 路径。Softpal 案例把 MAJOKOI 的运行时替换源码和另一篇字符范围教程分开核对，避免把两个构建的观察合并。[字体和流案例](../runtime-cases/README.md)

## 动态替换与教程报告

Majiro Winter Polaris 源码尝试通过 MJO 地址差查找译文，并将结果转成 GB2312。现有源码没有把译文节点写入显示缓冲区，TextOutA 也没有出现在安装列表中，因此本地文档把它记录为数据流审计结果。Majiro v3 博客教程则展示了从文件 I/O、解密后的 MJO 缓冲区到显示调用点的追踪思路，地址只绑定示例构建。

ShiinaRio v2.50 教程报告了主 EXE 和 start.scn 两处字符边界、GBK 文本、标点和 Ruby 分支。Silky/GSIWin Akeiro 固定提交包含 DBCS、脚本、静态字符串、字体和资源路径。Majiro AISURUZUMA 固定提交主要涉及标点、字体以及注册表和消息框的 W API wrapper。三组资料都需要目标版本独立复核。[本地教程摘录](../tutorials/yurisizuku-reverse-series.md)

## 上游与重实现源码

KiriKiri Z、ONScripter-EN、OpenHSP、Ethornell、CMVS/CVNS、RealLive、SiglusEngine、NeXAS、XSystem4、YU-RIS、LiveMaker 和 CatSystem2 的本地实现笔记，用来对照公开源码中的 decoder、编码配置、字符串类型、字体和布局路径。每个项目按提交号归档，结论只归属于该项目版本。[上游实现与源码路线](upstream-implementations.md)

## 使用案例的复核步骤

1. 固定目标 EXE、DLL、资源、字体和启动链的 SHA-256。
2. 用原始日文台词触发同一个显示位置，记录缓冲区、返回地址、长度和脚本偏移。
3. 插入短中文、长中文、控制码、Ruby 和无效编码，观察 decoder、字符步进和结束条件。
4. 单独记录测宽、换行、裁切、字体查询、glyph 索引和绘制参数。
5. 回归选项、历史、快速跳过、自动播放、存档重载、错误提示和窗口切换。

案例原始提交、状态和本地提取内容见 [外部资料本地来源索引](source-index.md)。
