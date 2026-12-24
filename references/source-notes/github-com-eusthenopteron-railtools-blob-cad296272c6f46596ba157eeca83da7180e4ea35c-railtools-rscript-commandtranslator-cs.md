# RScript/CommandTranslator.cs

## 资料卡片

- 原始网址：https://github.com/EusthEnoptEron/RaiLTools/blob/cad296272c6f46596ba157eeca83da7180e4ea35c/RailTools/RScript/CommandTranslator.cs
- 实际读取地址：https://raw.githubusercontent.com/EusthEnoptEron/RaiLTools/cad296272c6f46596ba157eeca83da7180e4ea35c/RailTools/RScript/CommandTranslator.cs
- 来源类型：github-fixed-file
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:50.791880+00:00
- 内容校验：aaf87d5588a72571b7c9ec2268587f40acbb4dd4b312f21899712c04eafc5b69

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/codex-rscript-liar-soft.md](../implementation-notes/codex-rscript-liar-soft.md)
- [references/sources.md](../sources.md)

## 提取内容

```csharp
﻿using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace RaiLTools.RScript
{
    /// <summary>
    /// Tries to convert the instructions of a GSC scenario file into sensible instruction objects.
    /// </summary>
    public class CommandTranslator
    {
        enum Commands
        {
            StartImage = 0x1a,
            CloseImageAndBlend = 0x1c, // (type: Type, steps, stepLength) Type(None, Smooth, Pattern, Flash, Dark)
            Event = 0x14, // (index, ?)
            Text = 0x51, // (?, voiceIndex, ?, ?, textIndex, ?)
            Sprite = 0xff, // (mode, position, imageNo, ?, ?), mode = 0 -> SET(position, image), mode = 1 -> CLEAR(position), mode = 2 -> ACTIVATE(position), position: [1, 6] (left -> right)
            Jump = 0x05, // (offset [from command block start])
            JumpUnless = 0x03,
            Add = 0xAA00,
            Assign = 0xF100,
            GreaterEquals = 0x5400,
            And = 0x3500,
            ReadScenario = 0xC8,
            Equals = 0x4800
        }

        private CommandTokenizer _Tokenizer;
        private GscFile _File;
        public CommandTranslator(GscFile file)
        {
            _File = file;
            _Tokenizer = new CommandTokenizer(file.CommandSection);
        }

        public IEnumerable<ICommand> GetCommands()
        {
            bool imageContext = false;

            foreach (var token in _Tokenizer.Enumerate())
            {
                switch ((Commands)token.Value)
                {
                    case Commands.StartImage:
                        imageContext = true;
                        yield return new ImageContextCommand(token);
                        break;
                    case Commands.CloseImageAndBlend:
                        imageContext = false;
                        yield return new ImageCommitCommand(token);
                        break;
                    case Commands.Event:
                        if (imageContext)
                        {
                            yield return new BackgroundCommand(token);
                        }
                        break;
                    case Commands.Sprite:
                        if (imageContext)
                        {
                            yield return new SpriteCommand(token);
                        }
                        break;
                    case Commands.Text:
                        yield return new TextCommand(token);
                        break;
                    case Commands.Jump:
                        yield return new JumpCommand(token);
                        break;
                    case Commands.Add:
                        yield return new AddCommand(token);
                        break;
                    case Commands.And:
                        yield return new AndCommand(token);
                        break;
                    case Commands.Assign:
                        yield return new AssignCommand(token);
                        break;
                    case Commands.GreaterEquals:
                        yield return new GreaterEqualsCommand(token);
                        break;
                    case Commands.JumpUnless:
                        yield return new JumpUnlessCommand(token);
                        break;
                    default:
                        yield return new UnknownCommand(token);
                        break;
                }
            }
        }

        public string GetDebugString()
        {
            return string.Join("\n", _Tokenizer.Enumerate().Select(token =>
                string.Format("[{0}] {1}: {2}", token.Index, token.Value.ToString("x4"), TokenParamsToString(token))
            ));
        }

        public string GetTranslatedDebugString()
        {
            return string.Join("\n", GetCommands().Select(command =>
                command.ToString()
            ));
        }

        private string TokenParamsToString(CommandToken token)
        {
            string concatenation = string.Join(" ", token.Params.Select(p => "0x" + p.ToString("x")))
                        + " (" + string.Join(", ", token.Params.Select(p => p.ToString())) + ")";

            if (token.Value == (int)Commands.Text)
            {
                concatenation += "(" + _File.Strings[token.Params[4] - 1] + ")";
            }

            return concatenation;
        }
    }
}

```

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

