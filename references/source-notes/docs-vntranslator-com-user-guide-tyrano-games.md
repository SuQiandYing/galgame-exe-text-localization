# Tyrano Games | VNTranslator

## 资料卡片

- 原始网址：https://docs.vntranslator.com/user-guide/tyrano-games
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:03.465250+00:00
- 内容校验：5cf42f03c05649dc0ebbb34d4923a0b9c94cdcbcb3b05a2727fad35572e7c9ae

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/engine-routes/supplemental/tyranoscript.md](../engine-routes/supplemental/tyranoscript.md)
- [references/sources.md](../sources.md)

## 提取内容

AutoTrans (Real-time In-game Translation)
AutoTrans
Tyrano Clipboard (dialog text to clipboard)
How to extract app.asar?
Use 7-Zip with plugin to open or extract app.asar
Download Asar.64.dll, Asar.32.dll from http://www.tc4shell.com/en/7zip/asar/
Put Asar.64.dll, Asar.32.dll into C:\Program Files\7-Zip\Formats
Open the .\GAME_DIR\resources\app\index.html in a text editor (VSCode/Noteped++), and then add a script:
<script type="text/javascript">
const tt=tyrano.plugin.kag.tag.text, vntranslator=tt.showMessage.bind(TYRANO), nc=navigator.clipboard;
tt.showMessage=(a,b,c)=>{ nc.writeText(a); return vntranslator(message_str=a,pm=b,isVertical=c); }
</script>

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

