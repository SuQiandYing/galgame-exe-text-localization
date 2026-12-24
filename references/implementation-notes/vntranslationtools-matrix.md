# VNTranslationTools 多引擎格式矩阵

## 资料范围

本页把 VNTranslationTools 归档仓库 README 中的引擎表、命令和 VNTextProxy 说明整理成调查入口。仓库是翻译工具项目，README 标注 MIT 许可并说明项目已经归档。它支持文本抽取、译文写回、预计算换行和部分 Windows 文本代理。工具覆盖的文件格式可以帮助确认资源候选和文本字段，不能单独证明商业游戏 EXE 使用同一 decoder、长度单位、测宽或绘制路径。

完整来源正文保存在[本地来源卡片](../source-notes/github-com-arcusmaximus-vntranslationtools.md)。使用本页时先固定目标文件哈希，再按目标版本复核实际加载路径和显示调用链。

## 支持路线

| 路线 | 常见文件或参数 | 工具层观察 | 进入运行时调查时先核对 |
|---|---|---|---|
| AdvHD | .ws2 | 可按文本字段抽取和写回 | 脚本版本、跳转字段、文本控制码和目标 EXE 的 renderer |
| ArcGameEngine | .bin | 以格式名选择脚本解析器 | .bin 是资源容器还是脚本，字符串边界和索引表 |
| Artemis | .asb、.ast、.txt，文本文件可用 --format=artemistxt | 支持场景文本抽取 | AST 版本、变量插值、Lua 或原生模块是否参与显示 |
| BGI / Ethornell | 无固定扩展名，使用 --format=ethornell | 支持 Buriko 编译脚本路线 | 03 记录、Shift-JIS NUL 结尾、脚本解密和字体 fallback |
| CatSystem2 | .cst | 支持 CST 文本 | CST 版本、字符串编号、INT 加载顺序和字体资源 |
| Cyberworks C,system | .a0 | 支持 C,system 文本 | .a0 的字段结构、控制码、长度字段和实际加载 DLL |
| KaGuYa | message.dat | 以消息表为文本入口 | 消息表版本、记录编号、换页和姓名字段 |
| KiriKiri | .ks、.scn、.txt，文本文件可用 --format=kirikiriks | 支持脚本文本抽取 | KAG 版本、XP3 或松散文件覆盖、标签和换行处理 |
| Majiro | .mjo | 支持 MJO 文本 | MJO 代际、脚本解密、文本指针和显示前替换位置 |
| Musica | .sc | 支持 Musica 脚本 | .sc 是脚本还是资源表、字符串终止和执行路径 |
| Mware | .nut | 支持 Nut 脚本文本 | Nut 版本、字节码对象、字符串池和脚本 VM |
| Propeller / Stuff Script Engine | .msc | 支持 MSC 文本 | 作品代际、跳转引用、控制码和字体调用 |
| RealLive | .txt，使用 --format=reallive | 支持 RealLive 文本模式 | 文本文件是否为运行时输入、控制码、历史和选择分支 |
| Ren'Py | .rpy | 支持脚本文本 | 脚本编译状态、translation block、字体 fallback 和 displayable |
| SH System | .hst | 支持 HST 文本 | HST 版本、记录边界、编码和原生绘制路径 |
| Silky's / AI6WIN | .mes、.map | 支持消息和映射文件 | AI6WIN 代际、消息索引、字符表和字体路径 |
| Qlie | .s | 支持脚本文本 | pack 版本、脚本解密、AST 或字符串对象和实际 hook |
| Softpal | script.src，要求同目录有 text.dat 和 point.dat | 支持脚本与定位表组合 | 三个文件的版本对应关系、PAL.dll 字符范围和 glyph 路径 |
| SystemNNN | .nnn、.spt | 支持 SystemNNN 脚本 | NNN 版本、字符串表、控制码和加载顺序 |
| Tmr-Hiro ADV System | .srp，无扩展名时可用 --format=tmrhiroadvsystemtext | 支持文本模式选择 | SRP 记录、跳转、文本长度和目标程序版本 |
| Whale | .txt | 支持 Whale 文本模式 | .txt 是否为场景脚本、控制码、换页和字体 |
| YU-RIS | .ybn | 支持 YU-RIS 脚本 | YPF/YSTB 代际、YBN 字符边界、CP932 tunnel 和绘制调用 |

## 基本使用顺序

1. 只把原始场景文件放进输入目录。不同格式混放时，工具可能无法判断解析器，先按扩展名和文件头分组并保存分组清单。
2. 先做完整抽取，再保存原始文件和抽取日志的 SHA-256。抽取结果中的文本键、记录编号、声音文件、控制码和原始长度要一起保留。
3. 使用 JSON 或表格编辑译文时保留键、数组顺序、控制字段和未知列。重新写回后比较原始与输出的字符串数量、长度字段、偏移和校验数据。
4. 只有确认游戏加载了输出文件，才进入运行时追踪。记录文件打开、解密或解压返回点、decoder、内部字符串、测宽、换行、字体查询和最终绘制调用。
5. 译文变长时先确认工具是否重建了引用，或文本是否通过字符串编号、数据库字段或字符串池引用。未确认前不做固定长度填充和全局字节替换。

## 文本和排版边界

### 角色名和对白

工具会把部分作品的角色名写入 names.xml，再用于后续抽取的预填充。这个文件属于翻译编辑便利层，不能默认它是游戏运行时的唯一姓名表。目标程序若把姓名、对白、选项和历史分别走不同函数，必须分别追踪和回归。

### 换行

VNTranslationTools 的 README 提到单宽字体和比例字体两套预计算换行器。预计算换行能把换行标记写入脚本或翻译结果，但它不能替代目标运行时的测宽验证。需要记录换行器使用的字符表示、像素宽度、控制码占用和目标窗口宽度。

### Shift-JIS 扩展映射

工具可以把无法用 CP932 表示的译文字符映射到未使用的 Shift-JIS 码点，并在 sjis_ext.bin 中保存映射。VNTextProxy 在绘制前再把这些码点恢复成原字符。这个方案要求目标程序实际使用代理支持的绘制路径，并且字体能够提供恢复后的字形。它不等同于把目标脚本 decoder 改成 UTF-8，也不覆盖私有字库、图片文字或没有经过代理的调用。

### VNTextProxy

来源 README 描述的代理 DLL 具有以下局部能力：

- 通过 GDI TextOutA 和 Direct2D ID2D1RenderTarget::DrawText 调整非 Shift-JIS 字符的绘制位置。
- 从游戏目录加载同名字体文件，并在特定路径强制使用自定义字体。
- 对部分窄字符游戏提供非 Shift-JIS 字符显示、路径和输入兼容处理。
- 目标程序没有引用预设代理 DLL 时，可以生成其它 DLL 的代理入口。
- 游戏专属 hook 需要在 EnginePatches.cpp 中单独增加。

这些能力只说明代理项目的设计范围。实战时要确认目标程序是否调用了同一 API、是否在测宽前已经丢失原字符、代理 DLL 是否被实际加载，以及 A/W 或 Direct2D 的长度参数是否与缓冲区表示一致。

## AI 调查清单

- 固定目标游戏的主 EXE、实际加载 DLL、场景文件、字体和翻译表的 SHA-256。
- 选一条含假名、日文汉字、中文、换页、选择、变量和 Ruby 的真实文本，记录它在文件中的偏移或键。
- 记录工具抽取的原始字节、控制码、字符串编号、原始长度和译文长度。
- 确认输出文件是否被启动器或主程序实际打开，排除只改了未加载副本的情况。
- 分开确认 decoder、内部字符串表示、输入长度、内部长度、测宽长度、绘制长度、字体和 glyph 缓存。
- 检查角色名、对白、选项、历史、快速跳过、自动播放、换页、Ruby、存档和错误提示。
- 把工具成功、代理 DLL 成功和目标游戏运行成功分别记录，只有目标版本的完整回归才能进入自动迭代记录。

## 证据等级

| 证据 | Skill 中的写法 |
|---|---|
| README 的引擎表 | 文件和工具候选，保留版本与参数 |
| 抽取/写回成功 | 资源结构和字段仍可读，继续检查运行时加载 |
| VNTextProxy API 说明 | 代理项目支持的局部 API 路径，继续确认目标程序是否调用 |
| 目标 EXE/DLL 动态追踪 | 指定构建的 decoder、长度、字体或绘制观察 |
| 完整回归与文件指纹 | 指定构建的版本级成功记录 |

## 本地来源

- [VNTranslationTools 来源卡片](../source-notes/github-com-arcusmaximus-vntranslationtools.md)
- [资源工具与本地化工作流](../local-library/tooling-and-format-workflow.md)
- [运行时分支追踪](../runtime-branch-tracing.md)
- [实战经验自动迭代](../iteration/README.md)

