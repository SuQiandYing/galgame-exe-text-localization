# include/text.h

## 资料卡片

- 原始网址：https://github.com/kagaminehaku/OpenNeXAS/blob/1bdbb98e4d1225d4bd492bd751f357cb83097ebe/src/OpenNeXAS.Core/include/text.h
- 实际读取地址：https://raw.githubusercontent.com/kagaminehaku/OpenNeXAS/1bdbb98e4d1225d4bd492bd751f357cb83097ebe/src/OpenNeXAS.Core/include/text.h
- 来源类型：github-fixed-file
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:38.353344+00:00
- 内容校验：b50dc25746d282d431c8d3a28c478ffeb297748ba6ff4b722048f6a24e684784

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/nexas-reimplementation.md](../implementation-notes/nexas-reimplementation.md)

## 提取内容

```c
#pragma once

#include <cstdint>
#include <string>
#include <string_view>

namespace nexas {

// Shift-JIS (CP932) as used by the game files → UTF-8. Unmapped bytes become U+FFFD.
std::string sjis_to_utf8(std::string_view sjis);

// UTF-8 ↔ UTF-32 (the engine keeps message text as code points so that per-character
// data lines up with the UI's characters; game text is all in the BMP).
std::u32string utf8_to_utf32(std::string_view utf8);
std::string utf32_to_utf8(std::u32string_view text);
void append_utf8(std::string& out, char32_t c);

} // namespace nexas

```

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

