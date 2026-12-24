# ExHIBIT 单游戏运行时补丁源码

## 固定来源与目标边界

该页检查两个固定提交里的 ExHIBIT 个案。第一份是 [YuriSizuku/GalgameReverse 的 soraironoorgan_patch.c](https://github.com/YuriSizuku/GalgameReverse/blob/f464b803ae344b7e09a429786977e0ff10a19be2/project/exhibit/src/soraironoorgan_patch.c)，源码自述 v0.1、2022-06-07 build。第二份是 [regomne/chinesize 的 ExHIBIT/hook_proj2/main.cpp](https://github.com/regomne/chinesize/blob/0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f/ExHIBIT/hook_proj2/main.cpp)，包含对 `resident.dll` 的固定 offset hook 和 patch。两者是不同补丁项目，均未在本项目的原版商业 EXE 上独立复测。

## `soraironoorgan_patch.c` 的活动路径

- DLL attach 调用 EXE、`resident.dll` 和 `sc00.dll` 三组安装函数。对 `sc00.dll` 安装 `MultiByteToWideChar` hook，但 hook 将 code page、flags、输入指针/长度和输出指针/长度原样传给原 API，没有把 CP932 改成 936 或 65001。
- `CreateFontIndirectA` hook 将 `lfCharSet` 设为 `GB2312_CHARSET`、字体名设为 `simhei`。`CharNextA` 也被列入 IAT hook，但当前文件没有展示其 hook 实现如何调整字符跨度。
- 源码给出的 ACPX/括号/空格字节替换路径不适用于本页目标。也没有将 GDI A 测宽/绘制转换成 W API 的证据。

## `ExHIBIT/hook_proj2` 的活动路径

- attach 时对 `resident.dll` 多个 RVA 做逐点指令字节差分，然后在 `resident.dll` 的加载、命令解释和字符串追加位置装 inline hook。目标 RVA 与注释中的反汇编上下文绑定。
- `MySetMbcp` 将参数覆写为 936，且在活动 `points2` 表中接到 `msvcr80.dll!_setmbcp`。字体 hook 将 `CreateFontIndirectA` 的 charset 设为 `0x86`。
- `MyOverwriteCP` 会把 EAX 设为 936，但 `points` 表中对此函数的地址 hook 处于注释状态。不要把它算成已执行路径。
- `MyCW` 是宽字符标题替换例程，但它未列入活动 hook 表。活动的 ANSI `MyCA` 会按特定 CP932 字节串匹配标题，并把指针改为中文串。
- 原始脚本/命令改动发生在 `MyLoadRld`、`MyProcCmds` 和 `MyAddString` 固定调用点附近。此代码含自定义注册约定与返回栈偏移，必须跟随该项目的 `Hook32` stub ABI 还原，不能只照抄 RVA。

## 证据结论

ExHIBIT 个案中同时存在字体 charset、CRT codepage、宽/窄字符串替换与引擎内部加载/追加 hook。它没有证明整个 ExHIBIT 系列统一使用某种 Windows decoder，也没有证明活动对话绘制由 GDI API 完成。先在目标版实测文本对象到测宽/绘制的调用链，再决定 `_setmbcp(936)` 是否覆盖目标文本路径。

