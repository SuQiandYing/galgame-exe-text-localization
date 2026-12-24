# Script/SCXReader.cs

## 资料卡片

- 原始网址：https://github.com/fengberd/MagesTools/blob/3b73030ab6046fca64aa3850682e7c5d82d34bdf/MagesLib/Script/SCXReader.cs
- 实际读取地址：https://raw.githubusercontent.com/fengberd/MagesTools/3b73030ab6046fca64aa3850682e7c5d82d34bdf/MagesLib/Script/SCXReader.cs
- 来源类型：github-fixed-file
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:50.739644+00:00
- 内容校验：c3fc23cfcd2adb9121bf57bcadfc28bc8e651b064d8479492c7f7a1f966d65de

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/legacy-engine-routing.md](../implementation-notes/legacy-engine-routing.md)
- [references/sources.md](../sources.md)

## 提取内容

```csharp
﻿using System;
using System.IO;
using System.Text;

using Mages.Script.Tokens;

namespace Mages.Script
{
    public class SCXReader : BinaryReader
    {
        public bool EOF => BaseStream.Position == BaseStream.Length;
        public readonly uint StringTable = 0, ReturnAddressTable = 0;

        public string Charset = null;
        public Encoding Encoding = Encoding.UTF8;

        public SCXReader(byte[] data, string charset) : this(new MemoryStream(data), charset) { }

        public SCXReader(Stream stream, string charset, string header = "SC3", Encoding encoding = null, bool leaveOpen = false) : base(stream, encoding ?? Encoding.UTF8, leaveOpen)
        {
            if (encoding != null)
            {
                Encoding = encoding;
            }
            if (Encoding.GetString(ReadBytes(header.Length)) != header || ReadByte() != 0)
            {
                throw new InvalidDataException("SCX header mismatch");
            }
            Charset = charset;
            StringTable = ReadUInt32();
            ReturnAddressTable = ReadUInt32();
        }

        public T ReadTable<T>(int offset, Func<T> callback)
        {
            long current = BaseStream.Position;
            BaseStream.Position = StringTable + offset * 4;
            BaseStream.Position = ReadUInt32();
            var result = callback();
            BaseStream.Position = current;
            return result;
        }

        public SCXString ReadString(int offset) => ReadTable(offset, () => new SCXString(this));

        public uint ReadReturnAddress(int offset) => ReadTable(offset, () => ReadUInt32());

        public char ReadChar(byte first) => Charset[((first & ~(byte)TokenType.TextMask) << 8) | ReadByte()];
    }
}

```

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

