# Sections/SectionConstString.cs

## 资料卡片

- 原始网址：https://github.com/crskycode/EntisGLS_Tools/blob/ccc67f537f56302fedae91b12ad8eff5ce8b4d62/CSXToolPlus/Sections/SectionConstString.cs
- 实际读取地址：https://raw.githubusercontent.com/crskycode/EntisGLS_Tools/ccc67f537f56302fedae91b12ad8eff5ce8b4d62/CSXToolPlus/Sections/SectionConstString.cs
- 来源类型：github-fixed-file
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:51.482876+00:00
- 内容校验：d300206ba97ee17d75d1ac9bcf3b50040cf2a7a8999d2813304df9049b3c142b

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/sources.md](../sources.md)

## 提取内容

```csharp
﻿using CSXToolPlus.Types;
using CSXToolPlus.Utils;
using System.Collections.Generic;

namespace CSXToolPlus.Sections
{
    public class SectionConstString
    {
        public List<ConstStringEntry> Strings { get; set; }

        public SectionConstString()
        {
            Strings = new List<ConstStringEntry>();
        }

        public void Read(SimpleBinaryReader reader)
        {
            var count = reader.ReadInt32();

            if (count > 0)
            {
                Strings = new List<ConstStringEntry>(count);

                for (var i = 0; i < count; i++)
                {
                    var entry = new ConstStringEntry();
                    entry.Read(reader);
                    Strings.Add(entry);
                }
            }
        }

        public void Write(SimpleBinaryWriter writer)
        {
            writer.WriteInt32(Strings.Count);

            for (var i = 0; i < Strings.Count; i++)
            {
                Strings[i].Write(writer);
            }
        }
    }
}

```

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

