# Godot

## 固定项目构建

记录 Godot 主次版本、导出模板、平台、PCK/资源包哈希、外部翻译文件、C# 程序集和 GDExtension。Godot 3 与 4 的资源类型和字体 API 不同，先检查该项目运行时版本与导出配置。

文本候选包括脚本、CSV/PO 翻译、StringName、资源属性、JSON 和动态生成字符串。项目的资源读取结果需要接回实际场景和文本控件，不能由 PCK 中出现文本直接推出 decoder。

## 追踪文本与布局

从同一条对白追踪 TranslationServer 或项目翻译逻辑、变量和复数替换、Label 或 RichTextLabel、Theme、FontFile、TextServer shaping 与最终 Canvas 绘制。检查富文本标签、自动换行、语言切换、fallback 字体、glyph 缓存和屏幕缩放。

Godot 项目层的 String 和翻译资源要沿引擎 API 处理。只有自定义 C/C++ 插件、GDExtension、外部 launcher 或文件接口实际传递窄字节时，才调查 CP932/GBK/UTF-8 decoder 和 EXE 补丁点。PCK 重打包、翻译资源和原生代码改动分别验证。

## 回归范围

测试对白、选项、变量、复数、富文本、存档、语言切换、常用中文、扩展字形、字体 fallback、长句和窗口变化。记录引擎版本、资源哈希、字体来源、测宽结果和最终绘制路径。

## 来源

- [Godot gettext localization](https://docs.godotengine.org/en/stable/tutorials/i18n/localization_using_gettext.html)
- [Godot FontFile](https://docs.godotengine.org/en/stable/classes/class_fontfile.html)
- [Godot TextServer](https://docs.godotengine.org/en/stable/classes/class_textserver.html)

