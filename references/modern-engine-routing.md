# 按需资料：托管与现代项目运行时路由

这页用于目标 EXE/DLL 启动托管、浏览器或项目型运行时，且当前编码故障已经定位到相关模块的情况。项目名称和文件特征帮助选择候选资料，目标版本的文本路径由实际调用轨迹确定。

## 观察到模块后选择入口

| 目标程序中已观察到 | 入口 | 重点检查 |
|---|---|---|
| Ren'Py/Python/SDL 运行时 | [Ren'Py 路线](engine-routes/supplemental/renpy.md) | translation、Text displayable、字体 fallback、renderer |
| Tyrano/WebView/DOM/Canvas | [Electron 与 WebView](engine-routes/supplemental/electron-webview.md)及[TyranoScript](engine-routes/supplemental/tyranoscript.md) | JS 字符串、IPC、native addon、measure 和 draw |
| RPG Maker 消息运行时 | [RPG Maker 路线索引](engine-routes/supplemental/README.md) | 版本、脚本对象、插件与消息绘制 |
| Unity Mono/IL2CPP | [Unity 诊断](engine-routes/supplemental/unity-runtime-diagnostics.md) | managed/native 边界、字符串表示、TMP 字形与 measure |
| Unreal Slate/UMG | [Unreal 路线](engine-routes/supplemental/unreal-engine.md) | FText/FString、Slate layout、字体资产与实际绘制 |
| Godot TextServer | [Godot 路线](engine-routes/supplemental/godot.md) | 字符串、shaping、fallback、glyph cache 和 Canvas renderer |
| 原生 GDI/DirectWrite/私有 atlas | [原生 Win32 路线](engine-routes/supplemental/native-win32.md) | decoder、字符步进、测宽与绘制参数 |

## 追踪步骤

1. 固定启动器、实际进程、加载模块、运行时版本和文件哈希。
2. 在目标游戏里重现同一文本，记录真实 decoder、内部字符串和绘制边界。
3. 区分字节数、内部字符串长度、字符计数和像素度量。
4. 仅按实际调用路径读取项目页，核对脚本或本地化通道接到哪个 decoder、layout、font 和 draw caller。
5. 目标版本回归后，记录模块指纹、证据和限制。

项目自带本地化系统能提供文本输入入口。EXE/DLL 运行时的编码、字符迭代和字体行为仍需分别核对。具体引擎资料见[补充路线索引](engine-routes/supplemental/README.md)。

