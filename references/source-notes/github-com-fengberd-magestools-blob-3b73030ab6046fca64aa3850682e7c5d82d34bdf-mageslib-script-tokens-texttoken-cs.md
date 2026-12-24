# Tokens/TextToken.cs

## 资料卡片

- 原始网址：https://github.com/fengberd/MagesTools/blob/3b73030ab6046fca64aa3850682e7c5d82d34bdf/MagesLib/Script/Tokens/TextToken.cs
- 实际读取地址：https://raw.githubusercontent.com/fengberd/MagesTools/3b73030ab6046fca64aa3850682e7c5d82d34bdf/MagesLib/Script/Tokens/TextToken.cs
- 来源类型：github-fixed-file
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:52.332228+00:00
- 内容校验：ca8ed53066f00221bc5b5480c69f120910515e29e531943554ae922b9b6750af

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/legacy-engine-routing.md](../implementation-notes/legacy-engine-routing.md)
- [references/sources.md](../sources.md)

## 提取内容

```csharp
﻿using System.Text;

namespace Mages.Script.Tokens
{
    public class TextToken : Token
    {
        public string Value;

        public TextToken(SCXReader reader) : base(TokenType.TextMask)
        {
            var sb = new StringBuilder();
            while (true)
            {
                byte next = reader.ReadByte();
                if (next == (byte)TokenType.LineBreak)
                {
                    sb.Append("\n");
                    continue;
                }
                else if (next == (byte)TokenType.Terminator || (next & (byte)TokenType.TextMask) == 0)
                {
                    reader.BaseStream.Position--;
                    break;
                }
                sb.Append(reader.ReadChar(next));
            }
            Value = sb.ToString();
        }

        public override void Encode(SCXWriter target)
        {
            foreach (var c in Value)
            {
                if (c == '\n')
                {
                    target.Write(TokenType.LineBreak);
                    continue;
                }
                target.WriteChar(c);
            }
        }

        public override string ToString() => "\"" + Value.Replace("\\", "\\\\").Replace("\n", "\\n").Replace("\"", "\\\"") + "\"";
    }
}

```

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

