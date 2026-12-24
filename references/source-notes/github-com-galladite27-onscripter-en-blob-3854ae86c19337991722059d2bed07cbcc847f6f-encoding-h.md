# 3854ae86c19337991722059d2bed07cbcc847f6f/Encoding.h

## 资料卡片

- 原始网址：https://github.com/Galladite27/ONScripter-EN/blob/3854ae86c19337991722059d2bed07cbcc847f6f/Encoding.h
- 实际读取地址：https://raw.githubusercontent.com/Galladite27/ONScripter-EN/3854ae86c19337991722059d2bed07cbcc847f6f/Encoding.h
- 来源类型：github-fixed-file
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:38.353344+00:00
- 内容校验：6ea0ca3eefc9c78f2aea1e671c7d5995141660071168e55242ca9254aa944fa3

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/onscripter-en.md](../implementation-notes/onscripter-en.md)

## 提取内容

```c
/* -*- C++ -*-
 * 
 *  Encoding.h - Character encoding handler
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

#ifndef __ENCODING_H__
#define __ENCODING_H__

class Encoding
{
public:
    enum { CODE_CP932 = 0,
           CODE_UTF8 = 1
    };
    
    Encoding();
    ~Encoding();

    void setEncoding(int code);
    int getEncoding(){ return code; };
    
    char getTextMarker();

    int getBytes(unsigned char ch, int code = -1);
    int getNum(const unsigned char *buf);
    
    unsigned short getUTF16(const char *text, int code = -1);

private:
    int code;
};

#endif // __ENCODING_H__ 


```

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

