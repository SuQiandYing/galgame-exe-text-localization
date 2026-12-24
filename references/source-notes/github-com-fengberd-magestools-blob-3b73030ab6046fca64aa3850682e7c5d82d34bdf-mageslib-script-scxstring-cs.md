# Script/SCXString.cs

## 资料卡片

- 原始网址：https://github.com/fengberd/MagesTools/blob/3b73030ab6046fca64aa3850682e7c5d82d34bdf/MagesLib/Script/SCXString.cs
- 实际读取地址：https://raw.githubusercontent.com/fengberd/MagesTools/3b73030ab6046fca64aa3850682e7c5d82d34bdf/MagesLib/Script/SCXString.cs
- 来源类型：github-fixed-file
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:50.789564+00:00
- 内容校验：949b1fd10a2d0eaa6b9bd33e3c175ffc36b9e6b0b9484fab52695164a57af6d2

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/legacy-engine-routing.md](../implementation-notes/legacy-engine-routing.md)
- [references/sources.md](../sources.md)

## 提取内容

```csharp
﻿using System;
using System.Text;
using System.Linq;
using System.Collections.Generic;

using Mages.Script.Tokens;

namespace Mages.Script
{
    public class SCXString
    {
        public bool IsEmpty => !Tokens.Any(s => s is TextToken);

        public List<Token> Tokens = new List<Token>();

        public SCXString(SCXReader reader)
        {
            while (!reader.EOF)
            {
                var type = (TokenType)reader.ReadByte();
                switch (type)
                {
                case TokenType.CharacterName:
                case TokenType.DialogueLine:
                case TokenType.Present:
                case TokenType.Present_ResetAlignment:
                case TokenType.RubyBase:
                case TokenType.RubyTextStart:
                case TokenType.RubyTextEnd:
                case TokenType.WTFToken:
                case TokenType.WTFToken2:
                case TokenType.SetAlignment_Center:
                    Tokens.Add(new Token(type));
                    break;
                case TokenType.SetFontSize:
                case TokenType.SetTopMargin:
                case TokenType.SetLeftMargin:
                case TokenType.WTFShort:
                    Tokens.Add(new ShortToken(type, reader.ReadInt16()));
                    break;
                case TokenType.SetColor:
                case TokenType.EvaluateExpression:
                    Tokens.Add(new ExpressionToken(type, reader));
                    break;
                case TokenType.Terminator:
                    return;
                case TokenType.LineBreak:
                    goto CREATE_TEXT;
                default:
                    if ((type & TokenType.TextMask) == 0)
                    {
                        throw new Exception("Unexpected token");
                    }
                CREATE_TEXT:
                    reader.BaseStream.Position--;
                    Tokens.Add(new TextToken(reader));
                    break;
                }
            }
        }

        public void Encode(SCXWriter target)
        {
            foreach (var t in Tokens)
            {
                t.Encode(target);
            }
            target.Write((byte)TokenType.Terminator);
        }

        public override string ToString()
        {
            var sb = new StringBuilder();
            foreach (var t in Tokens)
            {
                sb.Append(t.ToString()).Append(" ");
            }
            if (sb.Length == 0)
            {
                return "(empty)";
            }
            sb.Length--;
            return sb.ToString();
        }
    }
}

```

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

