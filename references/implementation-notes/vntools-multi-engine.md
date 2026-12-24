# VNTools 多引擎脚本与资源路线

## 资料范围

本页整理 Yamato6/VNTools 的固定提交 36493a72d0f4872ededc3a3c4aeef2db289ad2c3。仓库是 MIT 许可的 Python 工具集，README 将它定位为日文视觉小说的提取、翻译编辑和重打包工具。该提交把九类引擎或游戏运行时放在同一套 GUI/CLI 工具中，适合建立资源与脚本调查路线。

工具层证据只证明它怎样识别、提取和重建指定格式。它不能单独证明商业游戏 EXE 使用了相同的 decoder、内部字符串类型、测宽函数或绘制 API。下面的长度、编码和引用规则属于该仓库 README 与工具实现覆盖的格式范围。目标游戏仍要记录原始文件哈希并复测运行时。

## 统一工作顺序

1. 先按游戏样本确认引擎和版本。仓库 README 给出的样本包含 Hoshizora no Memoria、CROSS†CHANNEL、Maji de Watashi ni Koi Shinasai! S、Grisaia、Daitoshokan no Hitsujikai、Noble Works 和 Hoshi Ori Yume Mirai Perfect Edition。
2. 只读取自己的游戏目录，先完整提取，再保留原始归档和提取日志。工具的断点续提取、文件哈希和只重编码已修改文件的行为可以减少无关差分。
3. 对脚本先做文本抽取，再查看带有地址、字符串编号、声音文件和引用文本的中间文件。不要直接在编译脚本上做全局字节替换。
4. 如果格式使用绝对跳转、条件跳转、调用目标或函数指针，译文变长时必须让重建器重新定位引用。固定长度模式只能作为目标程序明确要求时的回退方案。
5. 把字体图集、字体文件、文本脚本和界面表分开验收。能重建脚本不代表中文字形、测宽和换行已经可用。

## 引擎矩阵

| 路线 | 典型文件 | 文本结构 | 译文长度规则 | 字体或图像线索 |
|---|---|---|---|---|
| FVP | BIN、HCB、NVSG | HCB 是包含对话、角色名和逻辑的栈式字节码，文本由 0x0E 指令内联保存 | 每条字符串长度为 1 字节，最多 254 字节。正常重建会重定位 jump、call、条件跳转和函数指针 | 支持字符表把译文字符映射到游戏已有的 Shift-JIS 字符，并用同一表生成替代字形 |
| Yeti/Regista | CPK、sn.bin、XTX | sn.bin 脚本含文本、跳转、switch 和 choice 目标 | 译文可以变长，重建时重定位跳转、switch 和选择目标 | font48.xtx 可拆成 A、R、G、B 四个 4-bit 通道检查字形图集 |
| AdvHD | ARC、WIPF、WSC | WSC 是脚本和控制流数据 | 译文可以变长，重建器重定位 jump 和 conditional block | WIPF 图片需要单独解码、合成透明度和回写 |
| NeXAS | PAC、BIN、DAT | BIN 脚本按字符串编号引用文本，DAT 还保存界面文字 | 脚本字符串可以任意长度，编号引用使代码位置不随文本移动 | 只有修改的文件重新编码，可输出整包或 UpdateN.pac |
| CatSystem2 | 加密 INT、CST、HG-3 | CST 文本按编号关联，台词可以附带声音文件 | 文本可以任意长度，编号引用不要求迁移脚本指令 | 归档口令从目标 EXE 读取。HG-3 图片和脚本重建要分开检查 |
| BGI/Ethornell | ARC、BurikoCompiledScriptVer1.00 | 编译脚本中的 Shift-JIS NUL 结尾字符串，03 记录常见台词和角色名 | 重建器把新字符串追加到文件末尾，再改 03 引用 | ASCII 资源名和控制字段不能误抽成台词 |
| KiriKiri 2 | XP3、scene.sdb、scenedata.sdb、scenepatch.sdb | 场景文字在 SQLite 数据库，保存台词、名字、显示名、选择、标题和声音关联 | KiriKiri 使用 Unicode，数据库文本可以变长。补丁文件按后加载顺序覆盖同名文件 | 脚本内的换行、百分号样式码和系统字体要保持独立字段 |
| SiglusEngine | Scene.pck、Gameexe.dat、DBS | 场景字节码通过字符串编号引用，CD_TEXT 显示字符串，CD_NAME 设置说话人 | 字符串表改变时字节码不变，译文可以变长 | Scene 文本是 UTF-16 语义。DBS 记录有 encoding 字段，0 表示 Shift-JIS |
| CrossChannel FS Engine | PD、DSF、DEF | script.pd、engscr.pd 和 tofscr.pd 分开保存脚本资源 | 工具 README 只确认 DSF/DEF 资源打包和 PackOnly/PackPlus 模式，未给出文本重建长度规则 | 文件名字段为 Latin-1，不能据此推断台词编码 |

## 重点边界

### FVP 的字符表不是通用 Unicode 支持

FVP 工具的字符表把无法直接写入 Shift-JIS 的译文字符映射到游戏可以读取的既有字符位，并让自定义字体绘制目标字形。该路线适合固定字体和固定字符集的游戏。它不把引擎内部字符串改成 UTF-8，也不证明所有汉字都能通过一个表承载。必须检查替代字符的字节长度、脚本上限和字体 advance。

### 变长脚本要验证控制流和存档

FVP、Yeti 和 AdvHD 的 README 明确提到变长文本会触发控制流引用迁移。NeXAS、CatSystem2、KiriKiri 和 Siglus 则主要通过字符串编号、数据库字段或字符串表引用文本。两类格式的共同验收点是文本长度、控制码、跳过、选择、声音关联和存档恢复。旧存档若保存脚本地址、场景编号或状态数据库，必须单独测试。

### 工具成功与运行时成功分开

资源工具成功写回只能证明文件结构仍然可读。运行时还要确认目标程序实际加载了重建文件、读取了译文字节、把文本解码成预期表示、使用正确长度测宽，并且字体或图集提供中文字形。任何一步没有证据时，资源索引标签应只记录为格式路线或待实测项。

## 给 Skill 的路由规则

- 发现 HCB、WSC、sn.bin、CST、Scene.pck 或 scene.sdb 时，先进入本页对应路线，再建立文件哈希和脚本样本记录。
- 看到译文变长时，优先寻找引用重定位、字符串编号或数据库字段。没有确认引用模型前，不允许固定长度填充或全局替换。
- 看到自定义 XTX、WIPF、HG-3、G00 或 TLG 时，把图片/字体处理列为单独阶段，不能把图像回写当成 decoder 验证。
- 看到英文补丁或另一语言文本时，把它当作对照资源。逐行对照不能证明译文编码、游戏内部长度和字体路径已经兼容。
- 只有目标 EXE/DLL 的动态调用、引擎源码的直接对应关系或本地实战报告能把格式路线升级为运行时兼容记录。

## 来源

- [VNTools 固定提交的仓库说明](https://github.com/Yamato6/VNTools/blob/36493a72d0f4872ededc3a3c4aeef2db289ad2c3/README.md)
- [FVP 工具说明](https://github.com/Yamato6/VNTools/blob/36493a72d0f4872ededc3a3c4aeef2db289ad2c3/fvp/README.md)
- [Yeti 工具说明](https://github.com/Yamato6/VNTools/blob/36493a72d0f4872ededc3a3c4aeef2db289ad2c3/yeti-engine/README.md)
- [AdvHD 工具说明](https://github.com/Yamato6/VNTools/blob/36493a72d0f4872ededc3a3c4aeef2db289ad2c3/advhd-engine/README.md)
- [NeXAS 工具说明](https://github.com/Yamato6/VNTools/blob/36493a72d0f4872ededc3a3c4aeef2db289ad2c3/nexas-engine/README.md)
- [CatSystem2 工具说明](https://github.com/Yamato6/VNTools/blob/36493a72d0f4872ededc3a3c4aeef2db289ad2c3/cs2-engine/README.md)
- [BGI 工具说明](https://github.com/Yamato6/VNTools/blob/36493a72d0f4872ededc3a3c4aeef2db289ad2c3/bgi-engine/README.md)
- [KiriKiri 工具说明](https://github.com/Yamato6/VNTools/blob/36493a72d0f4872ededc3a3c4aeef2db289ad2c3/krkr-engine/README.md)
- [Siglus 工具说明](https://github.com/Yamato6/VNTools/blob/36493a72d0f4872ededc3a3c4aeef2db289ad2c3/siglus-engine/README.md)
- [CrossChannel FS 工具说明](https://github.com/Yamato6/VNTools/blob/36493a72d0f4872ededc3a3c4aeef2db289ad2c3/fs-engine/README.md)

