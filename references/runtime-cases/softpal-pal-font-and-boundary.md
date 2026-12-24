# Softpal PAL 字体与字符边界个案

## 证据范围

此页并列两个 Softpal 相关的公开个案，二者不是同一游戏或同一补丁。固定源码个案来自 Nomeluka/GalPatches 提交 `0f02aa7b66c931c923fee2e0b3423dfae34919f9` 的 `MAJOKOICHS` 目录，提交日期为 2019-03-13。该目录包含 `MAJOKOI.exe`、`Pal.dll`、文本替换 DLL 源码和补丁说明。源码说明的是该仓库的固定发行版，不证明另一 Softpal 游戏或另一构建可复用。

第二个个案来自 madonghyu 的 x32dbg 文章，目标被描述为 Hearts 的《恋するココロと魔法のコトバ》及其 `pal.dll`。文章自己说明三处边界修改仍是试验性结果，边界含义尚未完全弄清。文章没有提供可直接复制的逐字节补丁表，因此只作定位与核验线索。

## MAJOKOI 文本替换路径

- `buildpatch.cpp` 从 `TEXT.dat` 与 `TEXTchs.dat` 生成 `patch.h`。生成数据包括原文位置映射 `ordermap`、最多 80,000 行的短文本表 `chstext[80000][40]` 和长文本缓冲 `chstextbuf`。这是一种离线建立索引、运行时查表的路径，不是归档解包器。两个输入文件没有随该目录提供，不能从仓库重建完整译文补丁。
- `patch.cpp` 以 `script_pos` 选择译文。导出函数 `signal` 设置脚本位置，`rewriteNM` 与 `rewriteTXT` 分别取名字和正文文本，再用 `memcpy` 写回游戏传入的地址。源码展示了字符串替换入口，但没有给出足以证明每条调用都由目标程序接通的独立运行记录。
- `rewriteTXT` 找到原缓冲区的终止 NUL 后把译文复制到 `base + 1`。该函数没有接收目标容量，也没有在复制前比较原缓冲区容量与译文长度。复核这个实现时，必须确认调用方分配空间或原串区域的实际可写容量。不能只因函数返回或画面出现文字，就推断长译文不会覆盖后续数据。
- `Pal.dll` 的补丁说明区分两种字形来源。一种从 `DEFAULT_FONT.dat` 读内置位图，另一种创建 Windows 字体并调用 `GetGlyphOutlineA` 取得位图。说明中选择的路线将设备句柄的字体模式改为 0/1、在 `PAL.dll` 的字体结构设置 `charset=0x86`，并替换字体名称。
- 说明还把 `MAJOKOI.exe` 内的字符边界检查列为单独补丁点。该检查地址、`PAL.dll` 地址和 `0x86` charset 都属于这份特定构建。`lfCharSet` 影响 GDI 字体字符集选择，不能视作把脚本字节 decoder 从 CP932 切换成 CP936 的证据。

### 复核该路线

1. 对目标 `MAJOKOI.exe` 和 `PAL.dll` 分别记录 SHA-256、架构和模块基址。用本构建的反汇编与调用栈重新定位 `PalFontBegin`、字形提取和边界判断，不直接写入仓库说明中的绝对地址。
2. 从一次对话绘制开始跟踪原始脚本文本指针、名字/正文分支、脚本位置索引、替换后 NUL 位置、文本长度和实际分配容量。对比短串与长串，检查历史回放和快速跳过路径是否再次使用同一缓冲区。
3. 在 `CreateFontA` 或 `GetGlyphOutlineA` 入口记录 `LOGFONTA.lfCharSet`、字符字节、返回值与 `GLYPHMETRICS`。把字体 charset、输入编码、程序自己的双字节判定分别记账。若修改字符范围，应验证 ASCII 标记、日文原文、译文双字节首/尾字节与行尾控制码。
4. 分开测试两条字形路线。系统字体路线检查字体选择、缺字 fallback 和 GDI 字形度量；内置 `DEFAULT_FONT.dat` 路线检查字形表索引、位图头、宽高、stride 与复制缓冲容量。只测试当前启用的路线不能证明另一条路线可用。
5. 在译文映射生成器上测试索引边界 `0xFFFF`、`0x10000` 和最大缓冲附近的偏移，并检查重复偏移和缺失译文。`buildpatch.cpp` 对长译文写多字节偏移的代码值得单独核验，源码中两次从 `endp >> 24` 取值，未见中间字节 `endp >> 16` 的写入。这个路径应在改造前用生成样本验证。

## Hearts / Softpal ADV System 字符判断个案

文章描述了 `CreateFontIndirectA`/`CreateFontA` 字体 charset 已修改后仍出现乱码的情况。作者继续跟到 `GetGlyphOutlineA` 调用之前的游戏侧双字节检查，观察到按日文字节范围分流的比较，再将其与 GB2312 译文字节不匹配联系起来。这个分层诊断很重要：字体 charset 改动本身不会改写前置的字符分类和解析流程。

文章记录的代码片段包含 `<` 标记和 `%` 加数字的特殊分支，因此需要先追清控制标记如何消费，再修改普通字节范围。作者还特别注明其三处边界改动的解释并不完整。文章所述范围不能直接用作 CP932、GB2312 或 GBK 的规范判定表。新补丁应按目标使用的 Windows 代码页调用严格转换 API 验证字节序列，并分别测量代码页转换、引擎字符步进、GDI 字形 lookup 和像素宽度。

## 不能从个案推出的结论

- `charset=0x86` 不是通用的 GBK decoder 开关，也不能修复脚本长度仍按 CP932 计算的问题。
- 修改一个 `GetGlyphOutlineA` 上游的条件分支不能证明名字、正文、Ruby、历史、选项与存档使用同一条路径。
- 仓库的 `rewriteTXT` 就地复制实现没有给出容量验证。没有目标缓冲区布局证据时，不能把它当作可直接复用的安全替换模板。
- 当前资料没有本项目对上述商品版的原始文件哈希、可重建输入数据或独立回归结果。这两条资料只提供源码观察和目标版本定位方法。

## 来源

- [Nomeluka/GalPatches 固定提交](https://github.com/Nomeluka/GalPatches/tree/0f02aa7b66c931c923fee2e0b3423dfae34919f9)
- [MAJOKOICHS/patch.cpp](https://github.com/Nomeluka/GalPatches/blob/0f02aa7b66c931c923fee2e0b3423dfae34919f9/MAJOKOICHS/patch.cpp)
- [MAJOKOICHS/buildpatch.cpp](https://github.com/Nomeluka/GalPatches/blob/0f02aa7b66c931c923fee2e0b3423dfae34919f9/MAJOKOICHS/buildpatch.cpp)
- [MAJOKOICHS/补丁详细信息.txt](https://github.com/Nomeluka/GalPatches/blob/0f02aa7b66c931c923fee2e0b3423dfae34919f9/MAJOKOICHS/%E8%A1%A5%E4%B8%81%E8%AF%A6%E7%BB%86%E4%BF%A1%E6%81%AF.txt)
- [Softpal ADV System 字符边界个案](https://blog.csdn.net/madonghyu/article/details/103572482)
- [Microsoft `GetGlyphOutlineA`](https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-getglyphoutlinea)
