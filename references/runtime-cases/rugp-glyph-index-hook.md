# rUGP 字形索引映射 hook

## 固定来源

来源为 [regomne/chinesize 的 Rugp/rugpHook](https://github.com/regomne/chinesize/tree/0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f/Rugp/rugpHook)，固定提交 `0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f`。项目使用全局 API trampoline hook。它展示字体和 glyph 索引路径，未显示通用 GBK/UTF-8 decoder，也未在本项目目标游戏上实测。

## 活动 API 修改

`InitApiHooks` hook `gdi32!CreateFontIndirectA` 与 `EnumFontFamiliesExA`，当 `LOGFONTA.lfCharSet == 0x80` 时改成 `0x86`。`GetGlyphOutlineA` hook 把字符参数 `*ch` 当作 16-bit `MapTbl` 下标，若索引不小于 `0x100` 且表项非零，就把调用参数替换为该映射值。随后 GDI 仍执行原 `GetGlyphOutlineA`。另有 `SetWindowTextA` 与 `CreateWindowExA` title hook。

## 如何解释这条路线

这是“把输入字符映射到已有/自定义 glyph 编号”的路线，不等于转换脚本编码。要验证，必须追踪调用方如何把多字节输入变成 `GetGlyphOutlineA` 的 `DWORD` 参数，确认 `MapTbl` 的初始化、字符范围、映射冲突、字体 charset、advance 宽度和布局缓存。函数代码没有改 `TextOutA` 或 `GetTextExtentPoint32A`，因此也不能由 glyph hook 推断整段中文文本已可正确排版。

