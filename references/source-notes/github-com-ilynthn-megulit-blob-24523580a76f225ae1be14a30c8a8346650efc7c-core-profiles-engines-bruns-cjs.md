# engines/bruns.cjs

## 资料卡片

- 原始网址：https://github.com/ilynthn/MeguLit/blob/24523580a76f225ae1be14a30c8a8346650efc7c/core/profiles/engines/bruns.cjs
- 实际读取地址：https://raw.githubusercontent.com/ilynthn/MeguLit/24523580a76f225ae1be14a30c8a8346650efc7c/core/profiles/engines/bruns.cjs
- 来源类型：github-fixed-file
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:30.684234+00:00
- 内容校验：3d8ce6fe8208fc3d3ef093f4521393e30f5854adeec7ed91cd19bc168674ad03

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/bruns-runtime.md](../implementation-notes/bruns-runtime.md)
- [资源输入候选索引中的 bruns 标签](../resource-candidates.md#tag-bruns)

## 提取内容

```text
// SPDX-License-Identifier: GPL-3.0-or-later
'use strict';
// Bruns exposes text through GDI. The E578 replay loses the text window
// without a dialogue visibility notification when the player hides the box.
module.exports={engine:'bruns',settings:{page:{probeDialogRecovery:true}}};

```

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

