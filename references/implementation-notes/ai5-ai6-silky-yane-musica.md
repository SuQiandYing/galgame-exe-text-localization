# AI5WIN、AI6WIN、Silky Engine、YaneSDK 与 Musica

## 页面定位

这份页面把几组容易被同一个扩展名混淆的传统引擎资料拆开。AI5WIN、AI6WIN 和 Silky Engine 都可能出现 .mes 或 .arc，工具 README 明确要求按引擎选择不同的解析器。YaneSDK 的 .dat 资料来自一个独立工具和公开重实现。Musica 资料来自一个公开重实现的 SC 本地化接口。它们都能缩短资源识别和写回调查，不能直接证明目标商业 EXE 使用相同的运行时路径。

## 快速分流

| 目标特征 | 先读的路线 | 先确认的内容 |
|---|---|---|
| .mes，脚本工具显示 AI5WIN | AI5WIN | 脚本版本 0、1、2，命令表，消息断点和对应的 .arc 版本 |
| .mes，脚本工具显示 AI6WIN | AI6WIN | 脚本版本 0 或 1，STR_PRIMARY，消息断点和 AI6WIN 专用归档 |
| .mes，脚本工具显示 Silky Engine | Silky Engine | 加密字符串、0x0A/0x0B 操作码、MAP 字符串补丁和 Silky 专用归档 |
| .dat，文件名是 CP932，旁边有 .lst | YaneSDK | .dat 头部、.lst 是否必要、条目偏移和内容加密范围 |
| .paz 与 .sc，或 Musica 重实现接口 | Musica | PAZ 归档角色、SC 展开状态、原始编码和字符串哈希表 |
| EAGLS 资源包或脚本候选 | EAGLS | 目标程序实际打开的资源文件和脚本文本边界 |

## AI5WIN

AI5WINScriptTool 的固定 README 把 .mes 说明为可反汇编和重新组装的脚本。它将脚本分为自由字节、命令和标签三类，并把版本分为 0、1、2。版本 0 主要出现在较早作品，版本 1 处于中间时期，版本 2 处于较新作品。README 把最早的 -1 版本列为不支持路线，因此不能看到 .mes 就套用同一套命令表。

工具支持修改完整脚本结构。对白过长时可以在脚本中插入 NEW_LINE，或者使用等待点击、清空消息框和重置文字光标的一组指令制造消息断点。这个结论属于脚本工具层，目标程序仍需确认是否加载了重新组装的文件，以及姓名、选项、历史是否走同一条路径。

AI5WINArcTool 进一步把 AI5WIN 的 .arc 与 Silky Engine、AI6WIN 的 .arc 分开。README 记录了两个 AI5WIN 归档版本。标准归档使用 2.1，非标准归档使用 2.2。工具会在解包后写出 .key 文件，里面保存重新打包所需的密钥和名称槽位大小。重新打包前必须保留条目顺序、名称槽位和归档版本，不要因为扩展名相同就切换到其它引擎的归档工具。

固定提交中的 ai5win_arc.py 给出了一条可核对的格式线索。头部以 4 字节条目数开始，名称使用 CP932 并经过单字节异或混淆，后面保存压缩大小和数据偏移。代码尝试 12、20、30、32 和 256 字节名称槽位，并使用 Silky 变体的 LZSS 压缩实现。这里的源码只证明该工具对所列归档结构的处理方式，不能把名称混淆或 LZSS 处理推广到所有 AI5WIN 作品。

## AI6WIN

AI6WINScriptTool 的固定 README 说明 .mes 可以完整反汇编和组装，版本 1 用于大多数作品，版本 0 用于较早作品。工具说明 #0- 是自由字节，#1- 是命令，#2- 是标签。它还提供两类排版操作。行内换行使用 ESCAPE 和 STR_PRIMARY 的组合，消息断点使用一组界面控制指令后重新发出 MESSAGE 和 STR_PRIMARY。

AI6WINArcTool 的 README 明确提醒 AI6WIN 的 .arc 与 AI5WIN、Silky Engine 的 .arc 不是同一格式。它的测试标题只证明工具作者在列出的构建上使用过该工具，不等于所有 AI6WIN 游戏都能直接重建。调查时要把归档解包、脚本重组和原版程序加载分成三份日志。

## Silky Engine

mesScriptAsseAndDisassembler 的固定 README 将 .mes 标为 Silky Engine 脚本。它允许完整修改脚本，并提供行断点和消息断点。它还记录了一个影响复组的处理。反汇编时会把所有 0x0A 操作码改为 0x0B，避免引擎在新字符串上再次触发解密逻辑，导致拉丁字符和半宽假名损坏。这个变化应进入脚本差分报告，不能被当作普通换行符替换。

部分 Silky 游戏的字符串不在 .mes 中，而在 data.arc 内的 MAP 字符串补丁里。README 建议使用 MAPTool 处理这类文件。发现 .mes 没有对白时，应先搜索 MAP 文件和加载顺序，再判断是否需要改运行时。SilkyArcTool 说明 Silky 专用 .arc 使用一种 LZSS 变体，并且可解包和重新压缩。这个归档路线仍然不能替代目标 EXE 的 decoder 和字体检查。

AI5WIN、AI6WIN 和 Silky Engine 的工具之间不能互换。三套 README 互相列出对应工具，AI5WINArcTool 的源码注释也显示它复用了 Silky 的 LZSS 类，但这只说明实现复用，不代表归档格式相同。

AI5-SDL2 是另一个有价值的对照。它是 AI5WIN 的跨平台重实现，README 列出有限的支持作品，并提供标准输出或剪贴板文字钩子、可配置字体和窗口缩放。它能帮助确认 AI5WIN 类脚本的消息入口和字体配置，但它不是原版 AI5WIN EXE 的补丁，也不能凭它的支持列表给目标游戏下兼容结论。

## YaneSDK

yanesdkTool 的固定 README 只承诺处理 YaneSDK 的 .dat 文件。部分 .dat 需要同目录 .lst 才能正确提取，当前工具对这类情况的支持有限。README 还明确区分查看和解包、打包模式，因此看到了文件列表不代表内容已经成功重建。

固定提交中的 hikidat.py 展示了一种具体 .dat 结构。前 2 字节的条目数与 0x8080 做异或。每个条目有 0x100 字节的 CP932 文件名槽位，以及经过 0x80 异或处理的 4 字节大小和 4 字节偏移。内容使用源码内的固定密钥只处理开头的一段，超过密钥长度的尾部保持原样。这个行为属于该工具所针对的 .dat 变体，遇到另一种 YaneSDK 版本时必须重新确认头部、.lst 和密钥。

OpenJoey 的固定 README 把 YaneSDK 描述为早期 Windows 游戏 SDK，并说明仓库包含公开的 YaneSDK v1 到 v5 源码副本。OpenJoey 本身是针对另一类游戏数据的黑盒重实现。它能提供公开 SDK 结构的参考，不能证明某个 YaneSDK 商业 EXE 的文本函数或字体调用与它相同。

## EAGLS

EAGLS-Extractor 的固定 README 只声明它是 EAGLS 游戏脚本的提取和写回工具，没有给出公开的版本表、文本编码或运行时字体说明。因此当前路线只能把它作为脚本候选工具登记。使用时先记录它实际识别的文件、抽取条目数量和写回前后的字节差异，再回到目标 EXE 的文件读取和显示调用。没有这些证据时，不把 EAGLS 写成已经支持中文的通用引擎。

## Musica

shinki-emu-musica 是公开重实现中的 Musica 核心。其固定 README 提供一个离线 SC 本地化接口。调用者要先把 .sc 文件展开，再使用 localize-script-v1 和 UTF-8 JSON 翻译表。参数包含脚本主编码、翻译表版本、原始字节编码、姓名记录和对白记录。原始编码可以是 CP932 或 GBK，输出文字使用 UTF-8。

该实现使用 Musica 的 31 位滚动哈希定位显示字节，并用 SHA-256 保存审计指纹。哈希冲突时数组中第一条记录生效，姓名记录优先于对白记录。译文不能带 NUL，单条文本有 64 KiB 上限，参数和展开前后的 SC 文件也有明确大小上限。核心会验证重写后的脚本，再把保留原控制流的完整 SC 交给调用者。

这条路线适合建立 SC 字符串表、编码和变长写回的调查清单。它是重实现的接口行为，不是原版商业 Musica EXE 的运行时证明。目标程序仍需确认 PAZ 归档角色、SC 展开路径、字符串哈希实现、字体、测宽和绘制调用。

## 调查落地

1. 先对主 EXE、实际加载 DLL、归档、脚本和字体做 SHA-256，并保存扩展名与文件头。
2. 同名扩展名先按引擎分流。AI5WIN、AI6WIN 和 Silky Engine 使用各自的 .arc 工具，不能从文件后缀直接决定路线。
3. 对 .mes 先做反汇编和原文重组测试，记录版本选择、命令数量、字符串数量、标签数量和所有跳转迁移。
4. 对 YaneSDK .dat 记录条目数、名称槽位、大小、偏移、.lst 依赖和内容解密范围。
5. 对 Musica .sc 记录展开状态、主编码、姓名/对白哈希、控制流校验和原版程序是否真正读取输出。
6. 只有在目标程序显示了译文后，才进入 decoder、四类长度、测宽、字体、绘制和完整回归记录。

## 证据边界

工具 README 和固定源码支持文件候选、脚本结构、压缩或写回行为。公开重实现支持其自身的编码和布局实现。它们都不能单独提供闭源商业 EXE 的地址补丁。自动迭代记录只有在目标文件指纹、运行时路径和回归矩阵齐全时才接受一次实战成功。

## 固定来源

- [EAGLS-Extractor README](https://github.com/innocentvoice/EAGLS-Extractor/blob/107cf858a0426195dfac10e8ba039198a16a4a8e/README.md)
- [AI5-SDL2 README](https://github.com/nunuhara/ai5-sdl2/blob/5530d045a24b7d53ef9c97626420a3bc595b0efd/README.md)
- [AI5WINScriptTool README](https://github.com/TesterTesterov/AI5WINScriptTool/blob/11134184abc9328d6df913401da3cd300048b88d/README.md)
- [AI5WINArcTool README](https://github.com/TesterTesterov/AI5WINArcTool/blob/89ff6ace88990ccb0065159691a03c7c016c8783/README.md)
- [AI5WINArcTool 归档实现](https://github.com/TesterTesterov/AI5WINArcTool/blob/89ff6ace88990ccb0065159691a03c7c016c8783/ai5win_arc.py)
- [AI6WINScriptTool README](https://github.com/TesterTesterov/AI6WINScriptTool/blob/ab32ab1937666d401e58a6c2da423dac80fa2b3d/README.md)
- [AI6WINArcTool README](https://github.com/TesterTesterov/AI6WINArcTool/blob/d890f4108dc69155af6d893dd728fce73ec30c90/README.md)
- [SilkyArcTool README](https://github.com/TesterTesterov/SilkyArcTool/blob/908a64d126883eec790d5eec445b00f3771a0d0e/README.md)
- [Silky Engine 脚本工具 README](https://github.com/TesterTesterov/mesScriptAsseAndDisassembler/blob/e7301f1b9ff1be15084594b6b4fdbf7c0f72ba41/README.md)
- [YaneSDK 工具 README](https://github.com/hiroshil/yanesdkTool/blob/73ec61503092f2318073b8ef55002d6ccb65792f/README.md)
- [YaneSDK .dat 解析实现](https://github.com/hiroshil/yanesdkTool/blob/73ec61503092f2318073b8ef55002d6ccb65792f/hikidat.py)
- [OpenJoey YaneSDK 说明](https://github.com/derplayer/OpenJoey/blob/d3322d7bfe84d932c92d3a8e558531065f3696cf/README.md)
- [Shinki Musica README](https://github.com/Project-Shinkirou/shinki-emu-musica/blob/ecc0dfabf284bd69c0eae15b7b8b7de497b5fd42/README.md)
- [Shinki Musica 格式与本地化说明](https://github.com/Project-Shinkirou/shinki-emu-musica/blob/ecc0dfabf284bd69c0eae15b7b8b7de497b5fd42/docs/en/cores/shinki-emu-musica.md)

