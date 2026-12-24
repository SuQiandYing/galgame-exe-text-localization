# GitHub - casept/mages-hook at 6f0a9854d6f1d50acd61e89bdf5da96c4bd654c8 · GitHub

## 资料卡片

- 原始网址：https://github.com/casept/mages-hook/tree/6f0a9854d6f1d50acd61e89bdf5da96c4bd654c8
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:49.496011+00:00
- 内容校验：b42f504831c1927e07ca15be6cd3cd18320d627dd0a755a55481e97f9776ac17

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/engine-routes/supplemental/mages.md](../engine-routes/supplemental/mages.md)
- [references/sources.md](../sources.md)

## 提取内容

Latest commit
History
5 Commits
agent
.gitignore
LICENSE
README.md
package-lock.json
package.json
tsconfig.json
MAGES. hook
Frida-based tool for hooking and reverse engineering MAGES. engine-based visual novels, mainly to aid in Impacto development.
Tested against Steins;Gate (Steam).
How to compile & load
Inject Frida into the game somehow, I use frida-gadget alongside wine_injector.
It should also be possible to use frida-server, at least when running under real Windows.
$ npm install
# Presumes Frida has been injected as gadget into the game
$ frida -H localhost -f Gadget -l _agent.js
Development workflow
To continuously recompile on change, keep this running in a terminal:
npm run watch
And use an editor like Visual Studio Code for code completion and instant
type-checking feedback.
About
Frida-based tool for hooking and reverse engineering MAGES. engine-based visual novels, mainly to aid in Impacto development.
Resources
Readme
License
Activity
Stars
0 stars
Watchers
1 watching
Forks
0 forks
Report repository
Releases
Packages
Used by
Contributors
Languages

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

