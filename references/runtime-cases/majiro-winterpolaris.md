# Majiro Winter Polaris 动态替换实验源码

## 固定来源

固定提交为 [YuriSizuku/GalgameReverse](https://github.com/YuriSizuku/GalgameReverse/tree/f464b803ae344b7e09a429786977e0ff10a19be2) 的 `project/majiro/src/winterpolaris_patch.c`。文件自述为 Majiro V3 的动态中文化实验 v0.1。源码中没有本项目独立运行的 Winter Polaris 原版 EXE、文件哈希或成功画面。

## 观察到的程序路径

- DLL attach 时设置主模块基址，安装字体 IAT hook，并在 RVA `0x42820`、`0x7EE00` 安装 inline hooks。代码把替换显示目标、当前 MJO 脚本结构、字符串缓冲区与 MJO 地址表硬编码在目标镜像偏移中。
- `showtext_hook` 从目标进程的 MJO 结构/字符串缓冲区推导当前地址差，再以地址查 `.ftexts` 索引，试图在显示前替换脚本字符串。这是运行时字符串引用路径，不是归档解包/重封装。
- `find_mjo_chstext` 把 `black_nodes[idx].textbuf` 拷到 `g_textbuf`，也查找 `white_nodes[idx_white]`。但随后没有把 `whitebuf` 或 `whitebufsize` 写入输出缓冲区，而是把原 `g_textbuf` 经 UTF-8 到 wide 再转 GB2312。按当前源码，这条函数体没有实现预期译文的拷贝，且原文未必可用 GB2312 编码。不能把源文件注释中的“dynamic chs”当作成功运行证据。
- `CreateFontIndirectA_hook` 将 charset 设为 GB2312 并选择 SimHei。`is_twobyte` 仅以首字节大于 `0x80` 分类双字节。`TextOutA_hook` 会强制计数为 2，但安装列表里并没有把该函数挂到 `TextOutA`，所以不能声称绘制 hook 已生效。
- `g_base` 初值 `0x400000` 被 DLL attach 覆写为模块地址，但多个数据/RVA 常量仍是这一特定目标的固定布局假设。重定位、版本差异和指令上下文均未在本项目验证。

## 复用边界

该源码可用来研究“脚本文本地址索引 + 显示前替换 + GB2312 输出”的尝试，也包含实际可见的接线与数据流缺口。它不是通用 Majiro 补丁模板。若复核该路线，应先验证 `black_nodes`/`white_nodes` 的字段语义和调用点，再证明替换缓冲区确实含译文，随后单独跟踪 CP936 解码、字符步进、测宽与最终绘制。

## 同系列 Majiro v3 动态分析文章

YuriSizuku 的 2021 年 Majiro v3 分析文章展示了另一款固定构建的动态追踪过程。文章先 hook 游戏静态链接的 `fopen`/`fread`，以 `scenario.arc` 文件名、文件偏移和调用返回地址区分索引读取与 MJO 脚本读取；随后从 MJO 载入函数返回值定位脚本名、解密后缓冲区和长度。文章记录的解密函数使用 SSE XOR 路径。该分析属于文章示例构建，不应把其中 VA 直接套到本页所审计的 Winter Polaris 源码或其它 Majiro 游戏。

文章展示的替换思路将当前 MJO 内文本地址差作为查找键，再在显示调用前选择译文。它强调显示点可能有多个，需通过 `showtext_screen`、预显示和推进到下一条文本等路径确认当前串及其脚本偏移。作者建议尽量靠近原文本进入引擎的位置替换，同时提醒丢失控制字符、长度/索引不同步和 DLL 注入兼容问题。

| 文章示例构建中的观察点 | 文章给出的地址/字段 | 研究用途 |
|---|---|---|
| 静态链接 `_fopen`、`_fread` | `0x488F86`、`0x48B609`，镜像基址示例为 `0x400000` | 记录打开的归档名、读取 offset、size 和返回地址，区分归档目录与 MJO 内容读取 |
| MJO 载入/解密函数 | `sub_440AB0`、解密调用 `sub_478E70` | 在返回后从结构体中检查解密缓冲区和大小；文章示例将大小放在 `context + 0x90`，缓冲指针放在 `context + 0xA4` |
| `showtext_screen` 显示路径 | call 位于 `0x4453FD`，当前文本引用经全局指针 `0x5D1A58` 取得 | 在屏幕绘制前关联 MJO 内文本地址与显示串，继续追踪名字/正文和控制符路径 |
| 推进到下一条文本 | `sub_43A750`，读取当前字并更新指针 | 复核字符/长度步进与脚本字节偏移的关系，观察 hook 是否改变后续指令解析 |

这些数值是文章中的单个 MAJIRO v3 程序 VA。其他构建必须先根据 PE image base、静态 CRT 封装、调用指令和数据交叉引用重定位，再用断点确认；不得把表内 VA 直接写进跨版本补丁。

文章的 native hook 示例将 UTF-8 翻译文件转换为 GB2312 字节后写回目标缓冲区，并用 `CreateFontIndirectA` 调整字体 charset。这里仍要把目标 EXE 的双字节判断、返回长度、缓冲区容量、测宽和 glyph API 分别验证。其示例使用固定基址和偏移，依赖 x86 调用约定和特定 MJO 内存布局，不构成其它构建的地址表。

来源为 [Galgame汉化中的逆向（六）：动态汉化分析，以 MAJIRO v3 为例](https://blog.schnee.moe/posts/GalgameReverse6/)。文章链接到的 `script/windows/win_hook.c`、`script/windows/injectdll.py` 和 `script/binary_text.h` 位于公开的 [GalgameReverse 仓库](https://github.com/YuriSizuku/GalgameReverse)，与上方锁定提交中的 Winter Polaris 补丁源码分别记录。

