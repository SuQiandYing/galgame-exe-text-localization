# RPG Maker MV 与 MZ

## 固定包结构

固定 RPG Maker 版本、NW.js 运行时、游戏目录和插件版本。检查 www/data、js/plugins、fonts、img/system、package.json、外置资源与打包内容。对白可能来自数据库、地图事件、公共事件、插件参数、代码常量或脚本生成值。

JSON 通过数据结构解析和重写，保留事件命令、数组顺序、数字、转义与插件参数。检查目标程序确实读取更新后的文件，不能只对解包副本做搜索。

## 沿 Chromium 文本路径诊断

从游戏窗口中的台词追到事件 JSON、插件、Window_Message、Bitmap.drawText、measureText、Canvas fillText 和 CSS 字体。检查控制字符、变量展开、文本速度、窗口高度、换行、字体 fallback 和动态加载。页面字符串可正确显示时，不需要改 EXE 的 ACP。若 native addon 或 launcher 另有窄字节输入，单独定位它们。

## 回归范围

测试对白、姓名、选项、菜单、物品、战斗、变量、插件文本、历史、自动播放、存档、字体、长句和窗口缩放。资源 JSON、插件 JavaScript、字体和 native module 分别记录哈希。

## 来源

- [RPG Maker translation tools](https://rpg-maker-translation-tools.github.io/rpgmtranslate/)
- [Translator++ 文档](https://dreamsavior.net/docs/translator/)
- [Tyrano/RPG Maker 工具边界](../../implementation-notes/vntranslationtools-matrix.md)

