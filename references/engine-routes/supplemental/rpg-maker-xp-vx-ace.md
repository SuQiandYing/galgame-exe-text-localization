# RPG Maker XP、VX 与 VX Ace

## 确认 RGSS 代际

固定游戏和 RGSS 代际，记录 Game.exe、RGSS DLL、Data 目录、脚本包和字体资源的哈希。XP、VX 与 VX Ace 的运行库、数据库格式和脚本对象不能互换。确认脚本是可读源码、编译脚本还是加密包，使用匹配版本的读取器。

## 追踪 Ruby 字符串到窗口

区分事件命令、数据库字段、脚本常量、动态字符串、图片内文字和系统文案。沿目标文本检查 Ruby String 字节、运行时 encoding、force_encoding/encode 调用、RGSS native bridge、Window_Base、Bitmap.draw_text、测宽和字体 renderer。一个来源字段的字节编码不能代表其它来源。

修改编码后检查正则、脚本 eval、变量替换、控制码、存档对象和动态插件。中文缺字时检查实际字体与 fallback。不要用不匹配代际的 RGSS DLL 替换原文件。

## 回归范围

测试对白、姓名、选择、菜单、战斗、变量、历史、存档、长行、字体 fallback 和脚本插件。需要更换 native DLL 时绑定 PE 版本、导出、调用约定和原件回滚。

## 来源

- [RPG Maker 资源和脚本路线](../../implementation-notes/vntranslationtools-matrix.md)
- [RPGMTranslate Qt](https://github.com/RPG-Maker-Translation-Tools/rpgmtranslate-qt)

