# 3854ae86c19337991722059d2bed07cbcc847f6f/Encoding.cpp

## 资料卡片

- 原始网址：https://github.com/Galladite27/ONScripter-EN/blob/3854ae86c19337991722059d2bed07cbcc847f6f/Encoding.cpp
- 实际读取地址：https://raw.githubusercontent.com/Galladite27/ONScripter-EN/3854ae86c19337991722059d2bed07cbcc847f6f/Encoding.cpp
- 来源类型：github-fixed-file
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:37.834579+00:00
- 内容校验：0eb33fc2372be678b3692d9bcd5307cbfb13aff191fa46ab61b15e159c8fe7b9

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/onscripter-en.md](../implementation-notes/onscripter-en.md)

## 提取内容

```cpp
/* -*- C++ -*-
 * 
 *  Encoding.cpp - Character encoding handler
 *
 *  Copyright (c) 2019-2020 Ogapee. All rights reserved.
 *
 *  ogapee@aqua.dti2.ne.jp
 *
 *  This program is free software; you can redistribute it and/or modify
 *  it under the terms of the GNU General Public License as published by
 *  the Free Software Foundation; either version 2 of the License, or
 *  (at your option) any later version.
 *
 *  This program is distributed in the hope that it will be useful,
 *  but WITHOUT ANY WARRANTY; without even the implied warranty of
 *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 *  GNU General Public License for more details.
 *
 *  You should have received a copy of the GNU General Public License
 *  along with this program; if not, write to the Free Software
 *  Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA  02111-1307  USA
 */

#include "Encoding.h"

extern unsigned short convSJIS2UTF16(unsigned short in);
extern unsigned short convUTF8ToUTF16(const char **src);

Encoding::Encoding()
{
    code = CODE_CP932;
}

Encoding::~Encoding()
{
}

void Encoding::setEncoding(int code)
{
    this->code = code;
}

int Encoding::getBytes(unsigned char ch, int code)
{
    if (code == -1) code = this->code;
    
    if (code == CODE_CP932){
        if ((ch & 0xe0) == 0xe0 || (ch & 0xe0) == 0x80) return 2;
    }
    else{
        if (ch < 0x80) return 1;
        if (0xc0 <= ch && ch < 0xe0) return 2;
        if (0xe0 <= ch && ch < 0xf0) return 3;
        if (0xf0 <= ch && ch < 0xf8) return 4;
    }

    return 1;
}

int Encoding::getNum(const unsigned char *buf)
{
    int n = 0;
    
    while(buf[0] != 0){
        int n2 = getBytes(buf[0]);
        n++;
        if (n2 > 1) n++;
        buf += n2;
    }

    return n;
}

char Encoding::getTextMarker()
{
    if (code == CODE_UTF8)
        return '^';
    
    return '`';
}

unsigned short Encoding::getUTF16(const char *text, int code)
{
    unsigned short unicode = 0;

    if (code == -1) code = this->code;
    
    if (code == CODE_CP932){
        if ((text[0] & 0xe0) == 0xe0 || (text[0] & 0xe0) == 0x80){
            unsigned index = ((unsigned char*)text)[0];
            index = index << 8 | ((unsigned char*)text)[1];
            unicode = convSJIS2UTF16(index);
        }
        else{
            if ((text[0] & 0xe0) == 0xa0 || (text[0] & 0xe0) == 0xc0)
                unicode = ((unsigned char*)text)[0] - 0xa0 + 0xff60;
            else
                unicode = text[0];
        }
    }
    else{
        unicode = convUTF8ToUTF16(&text);
    }

    return unicode;
}

```

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

