# AdvHD v1/v2 中文化运行时补丁源码

## 来源范围

固定来源为 [YuriSizuku/GalgameReverse 的 advhd_patch.c](https://github.com/YuriSizuku/GalgameReverse/blob/f464b803ae344b7e09a429786977e0ff10a19be2/project/advhd/src/advhd_patch.c)。文件自报 v0.2.6，称测试于《あやかしごはん》1.0.1.0、《BlackishHouse》1.6.2.1、《華は短し、踊れよ乙女》1.9.9.9，并称支持 AdvHD v1 和 v2。这是汉化补丁源码自述，不是本项目对三个原版二进制的独立复测。

## 运行时路径

DLL 入口读取 override\config.ini，再安装针对 Win32 API 和引擎内部函数的 hook。它不是把游戏 EXE 批量替换成另一种编码，而是让选定 API 按补丁配置解释翻译字节。源码默认结构值为 codepage 936 和 GB2312_CHARSET，配置可修改 codepage、charset 和 font。

v1 路线挂钩 CreateFontIndirectA，把 LOGFONTA 的 lfCharSet 和 lfFaceName 改为配置值。v2 路线在 Kernel32 导入表挂钩 MultiByteToWideChar 与 WideCharToMultiByte，并挂钩 CreateFontIndirectW 和 GetGlyphOutlineW。前两项令被挂钩模块的转换采用设定 codepage。读取路径带 .PNA 时保留调用者原 codepage，避免把该路径误当场景文本。字体 hook 把配置中的窄名字转换进 LOGFONTW.lfFaceName，指定 charset。字形 hook 按配置映射个别 Unicode 字符再调用原 GetGlyphOutlineW，适合游戏自己的 glyph fallback 问题。

另一条路径 hook CreateFileA/W。如果 override 目录下存在同名档案就重定向读取。这是松散文件覆盖，和 codepage hook 是两种不同机制。复现时分别验证 EXE 读到覆盖脚本以及覆盖脚本进入运行时后的转换方式。

## 目标版复现

先核验 v1/v2 分流与模块位数，再寻找 MultiByteToWideChar、WideCharToMultiByte、CreateFontIndirectA/W、GetGlyphOutlineW 的实际调用者。对同一段台词记录 codepage、cbMultiByte、cchWideChar、输出容量和输出长度。检查非 NUL 结尾缓冲区，不要把任意 API 输入都当成 C 字符串。

原版自定义解析器若在这些 Win32 API 之前就拆开 CP932 字节，IAT API hook 不会修复那个边界。即使转换成功，CP936 字节数也不等于 Unicode 字符数，仍需追踪后续长度、测宽和布局调用。使用映射表时，逐项核对 glyph 请求、测量和绘制是否采用一致的替换规则。

## 证据边界

源码未给出目标二进制 SHA-256、独立复测结果及所有历史记录和存档路径的覆盖情况。配置示例和原补丁内部 RVA 仅适用于它声明的目标版本。GetGlyphOutlineW 的替换不等于完整 Unicode shaping 或通用排版修复。

