# 祝姫 Steam v1.0.2 字体与 glyph API patch

## 具体目标

固定来源为 [YuriSizuku/GalgameReverse 的 iwaihime_patch.c](https://github.com/YuriSizuku/GalgameReverse/blob/f464b803ae344b7e09a429786977e0ff10a19be2/project/criware/src/iwaihime_patch.c)。文件写明目标为《祝姫》Steam v1.0.2，并提供 override/config.ini 的 fontname、fontpath 和 charset 设置。代码 hook CreateFontW、CreateFontIndirectW、GetGlyphOutlineW 与 CreateFileW。自定义 fontpath 会调用 AddFontResourceW。

两个字体 hook 可替换 face name 与 charset。GetGlyphOutlineW wrapper 调回原始 glyph 查询 API，没有从这段源码观察到它改变 codepage 或映射字符。CreateFileW hook 把存在于 override 路径的文件用松散覆盖读取。

## 怎样判断它的边界

这提供了一个直接程序运行时的中文字体/资源覆写案例，但不是 CP932 到 CP936/UTF-8 decoder patch。若原版字符串已是 UTF-16，这类 route 可能让现有绘字选择到目标字体。若字符串仍是 CP932 窄字节，换字体不产生中文字符。应在 target HDC 获取实际 LOGFONTW、font fallback 与 glyph query 结果，追踪原字串进入 GDI 前是否已 Unicode 化。

本项目依据作者声明的单游戏版本和源码 hook 核验，未独立运行目标商业 EXE。别把这个文件重命名成 version.dll 的加载方法当作所有 CRIWARE 游戏的统一注入/本地化接口。

