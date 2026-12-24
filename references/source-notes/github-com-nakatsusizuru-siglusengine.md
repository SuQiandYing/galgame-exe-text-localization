# GitHub - nakatsusizuru/SiglusEngine: SiglusEngine resource extraction and translation tools. · GitHub

## 资料卡片

- 原始网址：https://github.com/nakatsusizuru/SiglusEngine
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:44.337780+00:00
- 内容校验：3391c0e05f94dd0d46f4f537c56ebe2afbd06b90b14c0c7eaf5e60b25999227c

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/sources.md](../sources.md)

## 提取内容

Latest commit
History
1 Commit
game_ab1st
game_ginharu
russa_rewrite_tool
.DS_Store
README.md
lzss.cpp
lzss.h
readme.txt
SiglusEngine
汉化SiglusEngine的几个注意事项
1.首先找到2个key使用程序拆出ss文件
2.使用stringdump拆出程序内的文本
3.使用stringpacker打包文本
4.使用ScePacker将文件打包
5.修改游戏内容，干掉解压缩算法（之后会解决压缩问题）
如何修复文本间距问题：
修改setlocate的Japanese到chs即可
修改CreateFontW的字体和字符集编码到黑体和0x86
修改GDI32.CreateFontIndirectW的字体和字符集编码到黑体和0x86
About
SiglusEngine resource extraction and translation tools.
Resources
Readme
Activity
Stars
5 stars
Watchers
0 watching
Forks
3 forks
Report repository
Releases
Packages
Contributors
Languages

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

