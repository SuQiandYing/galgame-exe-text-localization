# VNTools 传统脚本路线

## 适用范围

本页汇总 FVP、Yeti、AdvHD、SiglusEngine 与 CrossChannel FS Engine 的格式和工具线索。它不是这些引擎原版 EXE 的统一 decoder 结论。具体格式和来源边界见 [VNTools 多引擎脚本与资源路线](../../implementation-notes/vntools-multi-engine.md)。

## 按目标文件建立路线

先固定主 EXE/DLL、脚本包和字体哈希，再用魔数、脚本版本和项目目录选择匹配工具。记录工具输出的字符串编号、文本控制命令、跳转、表偏移、长度字段和字符映射。不要依据一个可解包资源就断言目标运行时用同一编码。

## 接回 EXE/DLL 运行时

用游戏内台词对应工具抽出的脚本记录。跟踪目标程序从载入脚本、token parser、decoder、内部字符串、measure 到 draw 的调用链。若资料只证明脚本写回，则将其停留在资源路线。字体图集、图片、音频和视频回写分别记录。

变长脚本要核对偏移、跳转、选择、语音同步、自动播放和存档地址。目标运行时要测试中文边界、控制码和历史重绘。

## 来源

- [VNTools 多引擎脚本与资源路线](../../implementation-notes/vntools-multi-engine.md)
- [运行时案例索引](../../runtime-cases/README.md)

