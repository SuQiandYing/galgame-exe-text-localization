# Softpal PAL 运行时文字与字形路线

## 证据边界

Softpal 是 GARbro Brand/Engine 表中的标签，可能覆盖不同作品和代际。当前资料包含一个 MAJOKOI `MAJOKOI.exe`/`Pal.dll` 固定补丁仓库，以及另一个 Softpal ADV System `pal.dll` 字符范围文章。两者不是同一构建。GARbro 的 VAFS、BPIC、PAC 和 PGD 读取器只能说明资源候选，不能证明文字由哪一个模块解码。

## MAJOKOI 个案的文本和字形分层

Nomeluka/GalPatches 的 `buildpatch.cpp` 把 `TEXT.dat` 的原文位置生成 `ordermap`，再把 `TEXTchs.dat` 的短译文和长译文缓冲写进 `patch.h`。`patch.cpp` 以脚本位置选择 name/text，`rewriteNM`/`rewriteTXT` 将 NUL 终止译文复制到目标地址。这个路径说明了“脚本位置索引 → 显示前字符串替换”的程序边界。它没有随仓库提供输入文本，也没有本项目对商品 EXE 的独立运行记录。

补丁说明把字形分为 `DEFAULT_FONT.dat` 内置位图和 Windows `GetGlyphOutlineA` 位图两条路线。选择系统字体路线时，说明提到 `PalFontBegin`、`PAL.dll` 字体结构、`CreateFontA` 和 `charset=0x86`。内置位图路线则要求修改字符对应的字形头、宽高、origin、advance 和位图复制。两条路线不可混为同一个“换字体”动作。

`rewriteTXT` 以 NUL 终止查找长度并 `memcpy` 写入目标缓冲区，源码接口没有携带目标容量。复核任何类似补丁时，必须从目标程序确认缓冲区拥有者、可写容量和后续字段。译文比原串长时，看到文字出现不能证明没有覆盖堆或脚本对象。

## 字符范围和 GDI glyph 路径

另一个 Softpal ADV System 文章个案记录了修改字体 charset 后仍乱码的情况。作者继续追到 `GetGlyphOutlineA` 前的双字节范围检查，并观察到按 CP932 日文范围分流的条件。GB2312/GBK 字节进入旧范围判断时可能被丢到错误分支。文章自己说明三处边界改动仍未完全理解，不能把文章中的常量复制成通用 CP936 表。

复核时应在边界判断前后记录原始字节、控制标记、下一字节、分类结果和 glyph 请求。特别测试 ASCII `<`/`%` 等控制语法、CP932 lead/trail、GBK lead/trail、UTF-8 continuation byte 和行尾 NUL。修改字符判断后还要检查换行、advance、历史和姓名框。

## 固定版本的操作顺序

1. 对主 EXE 和 `pal.dll` 分别计算 SHA-256，确认 x86/x64、模块基址和实际加载文件。
2. 用一条可重复的对话同时跟踪文本来源、脚本位置、name/text 分支、转换 API、字符范围判断、`CreateFontA`/`CreateFontIndirectA`、`GetGlyphOutlineA`、测宽和最终绘字。
3. 先用短译文验证索引和 NUL，再用长译文验证容量、历史和重绘。
4. 记录当前启用的是内置 bitmap 或系统字体路线，分别验证字体 atlas、glyph metrics、advance、baseline 和 fallback。
5. 只在哈希匹配、指令上下文和调用约定均确认后制作等长/结构化补丁。

## 来源

- [Softpal PAL 字体与字符边界固定案例](../runtime-cases/softpal-pal-font-and-boundary.md)
- [Nomeluka/GalPatches 固定提交](https://github.com/Nomeluka/GalPatches/tree/0f02aa7b66c931c923fee2e0b3423dfae34919f9)
- [MAJOKOICHS/patch.cpp](https://github.com/Nomeluka/GalPatches/blob/0f02aa7b66c931c923fee2e0b3423dfae34919f9/MAJOKOICHS/patch.cpp)
- [Softpal ADV System 字符范围试验](https://blog.csdn.net/madonghyu/article/details/103572482)
- [Microsoft GetGlyphOutlineA](https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-getglyphoutlinea)
