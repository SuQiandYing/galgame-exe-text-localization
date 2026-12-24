# Silky's / GSIWin《あけいろ怪奇譚》运行时补丁源码

## 目标与证据

固定来源为 `yuugiri-ky/GalgameCoding` 提交 `92ab4b03f26bcc3828fbb65103cc18de580b1276` 的 `GSIWin/Akeiro/Patch/Patch/dllmain.cpp` 与 `str.h`。项目 README 称其为 Silky/GSIWin 引擎汉化工具。GARbro 中 `Silky's` 是 Brand/Engine 标签，不能证明同名全部作品运行相同二进制。当前没有此商品版 EXE、哈希、运行截图或完整调用轨迹，因此源码记录只绑定该补丁项目。

这个源码提供了实际安装到游戏进程的多个程序补丁。它适合说明字符边界、脚本读取、字体和内嵌窄字节文本如何同时影响汉化。仓库中另有 `SilkyArc` 资源工具，本文不以该工具作为运行时证据。

## 初始化路径与活动补丁

`DllMain(DLL_PROCESS_ATTACH)` 获取主模块并依次调用 `InstallPatches()` 与 `InstallHooks()`。活动安装列表包括：

| 安装函数 | 源码行为 | 层级 |
|---|---|---|
| `InstallDBCSPatch` | 遍历 24 个 RVA，按已识别的指令形状将指定立即数字节写为 `0xFE` | 游戏代码中的字符分类/边界逻辑 |
| `InstallFontPatch` | 将固定字体名替换为 SimHei，并把两个 `LOGFONTA.lfCharSet` 常量设为 `ANSI_CHARSET` | GDI 字体选择 |
| `InstallScriptPatch` | 修改读入字节/复制指令和一段重复拷贝逻辑 | 脚本解码/复制路径 |
| `InstallTextPatch` | 按引用表将 UTF-16 源定义编码为 CP936，并把目标字符串引用改指向新内存 | 固定内嵌文本 |
| `InstallFilePatch` | 将脚本归档名与资源节点名改为汉化版本 | 输入文件路由 |
| `InstallHooks` | IAT hook 菜单、字符串、对话框和消息框 API | UI 资源/错误窗口 |

`FindStringRefs()` 会扫描 `.text` 搜索字符串引用并通过 `WideCharToMultiByte(936, ...)` 生成数据，但 `InstallPatches()` 内对此函数的调用被注释掉。不要把它描述为当前启动路径的活动扫描器。实际安装的是预先记录的 `StringRefs` 表。

## 字符边界补丁

`InstallDBCSPatch` 保存 24 个相对模块基址的 RVA。每处先读 10 字节，按首 opcode `0x3C` 或 `0x80` 选择写入位置，再将该字节替换为 `0xFE`。源码注释称这是一组 DBCS 边界修复。该操作表明补丁作者在修改游戏代码中的比较常量，但仅从源码无法证明 24 个位置在所有发布版中都唯一、也不能证明每个条件对话路径都会执行。

对目标二进制应先核实每处 RVA 的指令解码、前后基本块、调用者和原立即数，再判断其属于 lead-byte 范围、trail-byte 范围还是其它分类。CP936、CP932 与 UTF-8 的合法字节语法不同。`0xFE` 常量不能作为通用 decoder 实现，也不能作为 UTF-8 支持证据。

## 脚本路径和文本替换

`InstallScriptPatch` 修改固定 RVA 上的几段代码。注释指出一处把读取到的英文低字节误从 `BH` 存储，补丁改为 `BL`；另一段被认为重复复制英文字符，补丁 NOP 31 字节。源码还将一个解密参数立即数设为零。它们说明脚本路径有游戏内代码修改，不能只靠把资源文件保存成 GBK 来修复。

`InstallTextPatch` 遍历 `StringRefs`，将 `StringDefs` 中的宽字符串通过代码页 936 编码到新分配的 `CHAR` 数组，再将目标模块中的静态引用替换为该指针。该路径用于一组已列出引用的固定字符串，不是全量运行时文本转换。`PatchWrite(addr, def.Ptr)` 的写入宽度和补丁 helper 实现需要结合 `util.cpp`/调用构建核实；在复用前确认 PE 位数、引用指令形式、目标内存寿命和指针宽度。

`InstallFilePatch` 把 `script.arc` 指向 `script.chs.arc`，并替换内部节点路径。这个步骤让程序选中译文文件，是输入路由层，不能据此认定文本 decoder 已切换为 CP936。

## 字体、UI 和错误消息

`InstallFontPatch` 改写一段固定长度字体名到 `SimHei`，并把两个字体结构中的 charset 值改为 `ANSI_CHARSET`。字体名称和 `lfCharSet` 的变化可能影响 GDI 字形选择，但不定义脚本字节到 Unicode 的转换。对话文本仍须沿实际 draw 路径验证宽度、换行和每个 glyph 的来源。

活动 `MineMessageBoxA` 同时构造 CP932 和 CP936 两份解码结果，但实际传给 `MessageBoxW` 的是 `ShiftJisToUcs2(lpText)`。因此这段活动 hook 将消息框文字按 CP932 解释，不会自动识别 GBK。菜单/对话框的 IAT hook 主要将主程序资源 ID 转到补丁 DLL 自带资源，也不是游戏正文 decoder。

## 版本化复现清单

1. 记录主 EXE 哈希、PE32/PE32+、模块基址、文件版本和补丁 DLL 哈希。此源码用 32 位 DWORD RVA 和固定指令布局，先核对架构。
2. 对 24 个 DBCS RVA 逐一保存原字节与反汇编。校验分支条件和被改立即数字节，不允许只依据 `code[0]` 判定指令。
3. 在脚本读取函数记录资源字节、解密前后缓冲、copy 长度和结束条件。分开验证原 CP932、GBK 和未声明为支持的 UTF-8。
4. 检查每条静态字符串引用是指针立即数还是内嵌数组。确认新分配缓冲区存活到最后一次显示，且所有调用者按 NUL 或正确长度读取。
5. 在测宽与绘字 API 处检查字体、实际传入编码、长度单位、控制 token、line break 和历史重绘。
6. 用补丁构建记录的原件比较每项差分。遇到不匹配版本要停止应用该 RVA 列表，重新定位后再生成该版本的补丁。

## 来源

- [Akeiro 补丁 dllmain.cpp](https://github.com/yuugiri-ky/GalgameCoding/blob/92ab4b03f26bcc3828fbb65103cc18de580b1276/GSIWin/Akeiro/Patch/Patch/dllmain.cpp)
- [Akeiro 补丁字符串与引用表 str.h](https://github.com/yuugiri-ky/GalgameCoding/blob/92ab4b03f26bcc3828fbb65103cc18de580b1276/GSIWin/Akeiro/Patch/Patch/str.h)
- [Akeiro 项目说明](https://github.com/yuugiri-ky/GalgameCoding/blob/92ab4b03f26bcc3828fbb65103cc18de580b1276/GSIWin/Akeiro/README.md)
