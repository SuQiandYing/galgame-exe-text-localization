# TyranoScript 与 TyranoBuilder

## 固定 Web 项目结构

确认 TyranoScript/TyranoBuilder 版本、游戏目录、启动器和实际 WebView。检查 data/scenario、配置、插件、字体、图片和打包层。脚本 tag、宏、变量、条件、选择项和页面文案需要按项目语法解析，JSON 资源不能用正则批量替换。

## 从台词追踪到绘制

选一条可复现台词，沿场景 tag 和变量替换追踪到 DOM、Canvas、CSS、WebFont 或图片。检查文本进入 renderer 前有没有插件转换、Node Buffer、TextDecoder 或 native bridge。UTF-8 页面可读不代表图片、系统窗口或原生 addon 的窄字符路径已改。

对 Canvas 与 DOM 分开记录字体、测宽和行布局。中文缺字时检查 font-face 实际加载、fallback、行高和文本框尺寸。WebView 资源重打包和 EXE/DLL 编码补丁分别验证。

## 回归范围

测试对白、角色名、选项、标签、宏、条件、变量、历史、存档、自动播放、字体、长行和图片内文字。记录游戏构建、脚本哈希与页面绘制路径。

## 来源

- [TyranoScript 翻译功能](https://tyranoscript.com/usage/advance/translate)
- [Tyrano 游戏工具文档](https://docs.vntranslator.com/user-guide/tyrano-games)
- [Electron 与 WebView 路线](electron-webview.md)

