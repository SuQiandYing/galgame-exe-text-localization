# Ren'Py

## 识别脚本与运行时

固定 Ren'Py 版本、启动器、发行平台、脚本目录、tl 语言目录、字体、原生扩展和实际加载模块。发行包可能包含可读 rpy、编译 rpyc 或两者。先确认目标游戏实际采用的脚本和翻译覆盖顺序，再决定读取器与运行时断点。

Ren'Py 文本对象、translation block 和 displayable 层负责游戏内文字。Windows EXE 通常是启动器入口。改启动器的代码页字段不会替代脚本翻译。

## 沿显示路径检查

从一条台词追踪脚本语句、变量插值、文本标签、translate 语句、Text displayable、样式和最终绘制。核对说话人、对白、选项、历史、存档标签和系统提示是否使用相同文本对象。

优先使用 Ren'Py 翻译目录和语言系统。保持变量、转义、格式标签、换页标记和上下文分化。中文缺字时检查实际选中的字体、fallback、行高和样式。只有原生扩展、系统对话框、路径或自定义 C/C++ renderer 使用窄字节时，才调查该 DLL 的代码页和字符长度。

## 回归范围

测试变量替换、富文本、选择按钮、历史记录、存档标签、语言切换、字体 fallback、长行和图片内文字。将脚本显示、启动器窗口和原生扩展结果分开记录。

## 来源

- [Ren'Py Translation](https://www.renpy.org/doc/html/translation.html)
- [Ren'Py Text](https://www.renpy.org/doc/html/text.html)
- [Ren'Py Style Properties](https://www.renpy.org/doc/html/style_properties.html)

