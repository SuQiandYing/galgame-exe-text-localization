# Unreal Engine

## 固定构建与文本资产

记录 Engine 版本、游戏构建、主 EXE 和模块哈希、Culture、Localization Target、Pak 和插件版本。文本候选包括 FText、String Table、DataTable、蓝图、UMG、配置、locres 和代码生成值。确认打包构建实际加载的 culture 和资源，不能把找到 locres 等同于显示内容来自该文件。

## 沿 UI 路径定位

从 UMG/Slate 中一条对白追踪绑定、FText 或 FString、格式化参数、文化切换和最终 Slate 文本布局。区分可本地化 FText、非本地化字符串和外部窄字节输入。中文缺字或行宽错误时检查字体资产、Composite Font fallback、字形范围、advance、Slate 自动换行和最小字体比例。

项目维护优先使用 Localization Dashboard、String Table 和目标 Culture。闭源构建分别验证 locres/Pak 更新、插件改动和 EXE/DLL patch。若怀疑 Windows code page，必须在 native module 中命中实际 decoder 或 A API caller，不能从 FText 资源格式推断。

## 回归范围

测试对白、姓名、选项、历史、变量格式化、复数、Culture 切换、存档、UMG 控件、字体 fallback、长行和高 DPI。记录文本对象类型、字体路径、测宽和 draw caller。

## 来源

- [Unreal localization tools](https://dev.epicgames.com/documentation/en-us/unreal-engine/localization-tools-in-unreal-engine)
- [Unreal text localization](https://dev.epicgames.com/documentation/en-us/unreal-engine/text-localization-in-unreal-engine)
- [Unreal fonts](https://dev.epicgames.com/documentation/en-us/unreal-engine/fonts-in-unreal-engine)

