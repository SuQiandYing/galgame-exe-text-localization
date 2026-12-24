# formats/text.cpp

## 资料卡片

- 原始网址：https://github.com/kagaminehaku/OpenNeXAS/blob/1bdbb98e4d1225d4bd492bd751f357cb83097ebe/src/OpenNeXAS.Core/src/formats/text.cpp
- 实际读取地址：https://raw.githubusercontent.com/kagaminehaku/OpenNeXAS/1bdbb98e4d1225d4bd492bd751f357cb83097ebe/src/OpenNeXAS.Core/src/formats/text.cpp
- 来源类型：github-fixed-file
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:37.940202+00:00
- 内容校验：06bc003b5cb95722cd073a66774b1b9eb7923a670633854bb8db6e0a3f7c6fb3

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/nexas-reimplementation.md](../implementation-notes/nexas-reimplementation.md)

## 提取内容

```cpp
#include "text.h"

namespace nexas {

#include "sjis_table.inc"

void append_utf8(std::string& out, char32_t c) {
    if (c < 0x80) {
        out += static_cast<char>(c);
    } else if (c < 0x800) {
        out += static_cast<char>(0xC0 | (c >> 6));
        out += static_cast<char>(0x80 | (c & 0x3F));
    } else if (c < 0x10000) {
        out += static_cast<char>(0xE0 | (c >> 12));
        out += static_cast<char>(0x80 | ((c >> 6) & 0x3F));
        out += static_cast<char>(0x80 | (c & 0x3F));
    } else {
        out += static_cast<char>(0xF0 | (c >> 18));
        out += static_cast<char>(0x80 | ((c >> 12) & 0x3F));
        out += static_cast<char>(0x80 | ((c >> 6) & 0x3F));
        out += static_cast<char>(0x80 | (c & 0x3F));
    }
}

static int lead_index(uint8_t b) {
    if (b >= 0x81 && b <= 0x9F) return b - 0x81;
    if (b >= 0xE0 && b <= 0xFC) return b - 0xE0 + 31;
    return -1;
}

std::string sjis_to_utf8(std::string_view sjis) {
    std::string out;
    out.reserve(sjis.size() * 3 / 2);
    for (size_t i = 0; i < sjis.size(); ++i) {
        uint8_t b = static_cast<uint8_t>(sjis[i]);
        if (b < 0x80) {
            out += static_cast<char>(b);
            continue;
        }
        if (b >= 0xA1 && b <= 0xDF) { // half-width katakana
            append_utf8(out, 0xFF61 + (b - 0xA1));
            continue;
        }
        int lead = lead_index(b);
        if (lead >= 0 && i + 1 < sjis.size()) {
            uint8_t t = static_cast<uint8_t>(sjis[i + 1]);
            if (t >= 0x40 && t <= 0xFC) {
                uint16_t c = kSjisTable[lead][t - 0x40];
                append_utf8(out, c ? c : 0xFFFD);
                ++i;
                continue;
            }
        }
        append_utf8(out, 0xFFFD);
    }
    return out;
}

std::u32string utf8_to_utf32(std::string_view s) {
    std::u32string out;
    out.reserve(s.size());
    for (size_t i = 0; i < s.size();) {
        uint8_t b = static_cast<uint8_t>(s[i]);
        char32_t c;
        int extra;
        if (b < 0x80) { c = b; extra = 0; }
        else if ((b & 0xE0) == 0xC0) { c = b & 0x1F; extra = 1; }
        else if ((b & 0xF0) == 0xE0) { c = b & 0x0F; extra = 2; }
        else if ((b & 0xF8) == 0xF0) { c = b & 0x07; extra = 3; }
        else { out += U'�'; ++i; continue; }
        if (i + extra >= s.size()) { // truncated sequence at the end
            out += U'�';
            break;
        }
        for (int k = 1; k <= extra; ++k) c = (c << 6) | (static_cast<uint8_t>(s[i + k]) & 0x3F);
        out += c;
        i += extra + 1;
    }
    return out;
}

std::string utf32_to_utf8(std::u32string_view text) {
    std::string out;
    out.reserve(text.size() * 3);
    for (char32_t c : text) append_utf8(out, c);
    return out;
}

} // namespace nexas

```

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

