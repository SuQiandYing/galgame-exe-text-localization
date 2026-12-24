# 现代引擎与项目本地化

## Ren'Py

Ren'Py 项目通常通过 translation block、tl/<language> 目录、字符串翻译和字体配置维护多语言。先确认发行包中的脚本、编译脚本、翻译目录、字体和 Ren'Py 运行库，再选择项目级翻译或运行时调查。变量插值、文本标签、选择项、历史、存档标签和样式需要一起回归。中文缺字从字体 fallback 和 Text displayable 检查，乱码从资源和原生扩展边界检查。[Ren'Py 本地化文档的本地存档](source-index.md)

## TyranoScript、RPG Maker MV/MZ 与 Electron

TyranoScript 和 MV/MZ 项目常把文本放在 HTML、JavaScript、JSON、事件数据、插件参数和字体资源中。JSON 必须按数据结构解析，保留数组、转义、数字和事件命令。Canvas fillText、CSS 字体、WebFont、measureText、WebView DOM 和图片文字分别验证。Electron 或 NW.js 发行包还需要检查 app.asar、resources、preload、renderer、Node Buffer 和 native addon。

这类项目的 UTF-8 页面能够显示中文时，仍需检查插件是否把字符串转成其它字节、Canvas 是否使用另一套字体、启动器是否使用窄字符路径。资源翻译、ASAR 重打包、代码签名和 native module 应按同一个版本组记录。[Tyrano、RPG Maker 和 WebView 的本地补充指南](../engine-routes/supplemental/README.md)

## RPG Maker XP/VX/Ace、2000/2003 与 Wolf RPG Editor

XP/VX/Ace 的 Ruby、RGSS DLL、Marshal 数据、事件命令、数据库和图片字体需要按版本分别解析。2000/2003 依赖 RPG_RT.exe、消息窗口字符映射、内置字体和控制码。Wolf RPG Editor 则需要先确认数据包、事件文本、图片字库和自定义运行时。工具读取成功只能说明资源结构被识别，目标 EXE 的 decoder、测宽和绘制仍由运行时调查确认。

这几类项目的回归范围包括消息、角色名、菜单、战斗、变量替换、颜色、换页、存档、文件名和错误提示。数据文件、运行时 DLL、字体和脚本代码应记录独立哈希。适配器或运行时替换必须绑定版本，避免把不匹配的 DLL 或脚本格式写入目标目录。[RPG Maker 与 Wolf RPG Editor 的本地补充指南](../engine-routes/supplemental/README.md)

## Unity Mono 与 IL2CPP

Unity 项目先识别 Mono 或 IL2CPP、Unity 版本、Localization Tables、TextAsset、ScriptableObject、AssetBundle、Addressables 和 TextMeshPro。项目内优先使用 String Table、Locale、Smart String 和字体资产。TextMeshPro 的 Font Asset、atlas、fallback、材质和动态 atlas 会直接影响中文显示。

Mono 调查需要绑定托管程序集哈希和场景加载路径。IL2CPP 调查需要同时绑定 GameAssembly.dll、metadata 和 UnityPlayer 版本。字符串对象通常在引擎内部保持 Unicode 语义，外部资源、插件、文件路径和自定义 renderer 仍可能引入代码页问题。运行时翻译插件、资源替换和原生补丁分别记录结果。[Unity 本地化与运行时诊断指南](../engine-routes/supplemental/unity-runtime-diagnostics.md)

## Unreal Engine

Unreal 的文本通常通过 FText、String Table、本地化资源、DataTable、蓝图或 UMG 进入运行时。项目级本地化需要检查 Culture、.locres、字体资产、Slate/UMG 的换行和格式参数。Pak、locres、反射、蓝图和插件路径分别固定版本。资源能被提取不等于原生 EXE 的字符转换已经改变。[Unreal 本地化指南](../engine-routes/supplemental/unreal-engine.md)

## Godot 与原生 Win32

Godot 4 通常通过 TranslationServer、CSV/PO、StringName、Theme 和 FontFile 处理文本。PCK、导出模板和资源导入状态需要与引擎版本一起确认。RichTextLabel、复数、占位符、字体 fallback 和字形缓存需要单独测试。

原生 Win32 自定义引擎需要直接追踪 MultiByteToWideChar、WideCharToMultiByte、GDI、DirectWrite、SDL、FreeType、D3D 字库或私有 atlas。将解码、内部表示、字符迭代、测宽、换行、字形查找和绘制拆成连续边界，再决定资源修改、运行时代理或机器码补丁的入口。[原生 Win32 本地补充指南](../engine-routes/supplemental/native-win32.md)
