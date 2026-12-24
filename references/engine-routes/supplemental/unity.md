# Unity

## 固定运行时与文本来源

确认 Unity 版本、Mono 或 IL2CPP、Player 架构、GameAssembly.dll、metadata、UnityPlayer、Localization 包和资源加载方式。追踪文本来自 Localization String Table、TextAsset、ScriptableObject、JSON、AssetBundle、Addressables、场景序列化数据还是代码常量。Unity serialized data 不能按普通 UTF-8 文件全局替换。

## 从 UI 追到字体

在同一场景追踪本地化表或脚本生成的字符串，检查 TMP_Text、旧 UI Text、输入框、Rich Text、自动换行和实际绘制。TextMeshPro 要核对 Font Asset 的字符表、atlas、fallback、动态构建设置、材质和缓存。发现缺字时验证最终选择的 Font Asset 和 glyph，而不是只确认系统安装了中文字体。

项目维护时优先使用 Unity Localization 的 Locale、String Table 和 Smart String。没有源码时，资源替换、托管程序集修改和 IL2CPP native patch 分开记录。IL2CPP 场景同时绑定 GameAssembly.dll、metadata 和 UnityPlayer 版本。不要把托管字符串的 Unicode 行为推广到文件 I/O、native plugin 或自定义 renderer。

## 回归范围

测试对白、姓名、选项、富文本、变量、历史、存档、场景切换、动态 atlas、fallback、长句和不同分辨率。分别记录资源路径、字符串表示、字体选择、测宽和最终绘制。

## 来源

- [Unity Localization Manual](https://docs.unity.com/en-us/engine/6000.7/manual/localization)
- [Unity Localization Tables](https://docs.unity.com/en-us/engine/6000.7/manual/localization/translations/tables)
- [TextMeshPro Font Assets](https://docs.unity3d.com/Packages/com.unity.textmeshpro@4.0/manual/FontAssets.html)
- [TextMeshPro Font Asset fallback](https://docs.unity3d.com/Packages/com.unity.textmeshpro@4.0/manual/FontAssetsFallback.html)

