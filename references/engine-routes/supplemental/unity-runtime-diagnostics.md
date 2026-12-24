# Unity Mono 与 IL2CPP 运行时诊断

## Mono 调查

固定 Unity Player、Mono 版本和托管程序集哈希。检查目标场景实际载入的 Localization Table、TextAsset、TMP Font Asset 和插件。可在 managed method 观察字符串进入 UI 前后的内容，并确认字符串以 UTF-16 code units 传入 native boundary 的位置。记录程序集、场景、组件、回调和文本来源。

运行时替换需检查组件生命周期、异步 Addressables、静态缓存、场景卸载和语言切换。不能只确认翻译 hook 捕获到文本就宣布画面已适配。

## IL2CPP 调查

同时固定 GameAssembly.dll、global-metadata.dat、UnityPlayer、架构和构建版本。定位 IL2CPP string 构造、managed-to-native 边界、TMP/旧 UI Text caller 与 glyph atlas。调用约定和对象布局只能来自目标版本的符号、源码或静态/动态观察。不要把不同 Unity 版本的 metadata 或结构偏移混用。

## 编码和字体边界

C# string 是 UTF-16 code unit 序列，native plugin、文件 I/O、脚本桥接和外部资源仍可能引入字节编码。检查每次转换的 code page、长度、错误处理和 buffer ownership。TMP Font Asset 要核对字符表、atlas、fallback、动态添加和缓存键。

## 回归范围

测试 TMP 与旧 UI Text、输入框、选项、历史、存档、富文本、异步资源、语言切换、emoji、扩展字形、分辨率和长句。报告 Mono/IL2CPP、模块哈希、文本路径、字体和绘制结果。

