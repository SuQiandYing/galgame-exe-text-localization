# System-NNN 与 DDSystem 工具链路线

## 资料范围

本页整理 abunomaru/VNTools 固定提交 9134d3196e583a111e7a4afa0604c3b256dc2886 的 README。工具面向 System-NNN 家族，资料表列出 PIL/SLASH、BlackCyc 和 CYCLET 相关作品，并覆盖 System-NNN、DDSystem、SPT、HXB、NNN、DDP2、DDP3、XTX 和 FXF 等格式。

这份资料说明资源工具怎样解包、抽取和写回。它没有证明任意商业游戏的 EXE 都使用同一 decoder、字体或布局路径。目标版本仍要固定 EXE、DLL、脚本、设置和字体的 SHA-256，再按调用链确认实际运行时。

## 支持对象

| 对象 | 识别特征 | 工具层处理 | 实战需复核 |
|---|---|---|---|
| System-NNN SPT | SPTHEADER0，通常位于解密后的 0x30 附近 | 解密、抽取、文本写回 | 加密键、字符串表、控制码和实际加载目录 |
| System-NNN NNN | --MESSAGEDATA | 读取开发脚本并抽取文字 | 发布版是否带 NNN 脚本，以及程序是否直接读取它 |
| DDSystem HXB | DDSxHXB，归档内可能显示为 DDWuHXB | 按文件长度派生的 XOR 解密，使用 UTF-16LE 读写 | 文件长度参与的密钥、字符串对象和显示布局 |
| DDP2 / DDP3 | 归档签名 DDP2 或 DDP3 | 解包、重打包和可选压缩 | 压缩标志、文件名编码、启动器选中的归档 |
| XTX / FXF | init/*.xtx 或 init2/*.fxf | 读取或修改字体、文本模式和窗口设置 | init2 存在时的优先级、FXF 解密和配置覆盖范围 |
| DWQ | .gtb 与 .gpk 配对 | 资源图片提取 | 图片文字、透明掩码和实际绘制图层 |
| VAW | .vtb 与 .vpk 配对 | 语音和音效资源提取 | 声音索引与脚本记录的对应关系 |
| WGQ | .wgq | BGM 资源识别 | 文件是否被当前作品使用 |
| MFT | .mft | 位图字库候选 | 字符顺序、位深、索引和运行时 glyph 查询 |

## 推荐流程

1. 复制原始游戏目录，保存主 EXE、DLL、spt、init、init2、归档和字体的哈希。不要在原始目录中直接执行写回。
2. 先运行 probe-exe，记录目标程序支持的 codeByte、字体设置、代理 DLL 入口和 Direct2D 迹象。探测结果只说明二进制中存在相关配置或入口，仍要确认启动时实际读取的文件。
3. 对 DDP2/DDP3 做解包并保留条目清单。只把同一格式的场景文件放入文本抽取目录，避免工具因混合文件无法选择解析器。
4. 抽取 JSON 后保留字符串编号、角色名、控制码、原始字节和原始长度。译文表要按编号回填，不能通过行号猜测对应关系。
5. 运行 qa 检查缺失的控制码、无法用 CP932 表示的字符、遗留日文、超宽行和超出窗口行数的记录。QA 通过只说明数据检查通过，不能代替游戏启动回归。
6. 写回脚本并重新打包。比较归档索引、脚本数量、字符串表偏移、压缩状态和文件哈希，确认启动器会读取输出归档。
7. 启动目标版本，分别回归对白、角色名、选项、历史、跳过、自动播放、换页、存档和错误提示。把资源写回结果与 EXE 运行时结果分开记录。

## SPT 的字符串表与长度

README 记录 SPT 经过解密后使用 CP932 文本，脚本头包含消息数、消息表偏移、字符串数和字符串表偏移。表项指向以 NUL 结尾的字符串。消息通常由角色名、换行和正文组成，选项位于另一张字符串表。

工具可以在译文变长时把字符串追加到文件末尾，再回填字符串表项。由于脚本指令按字符串表索引引用文本，支持追加的版本可以避免修改字节码。这个结论属于工具实现覆盖的 SPT 结构，仍要核对目标版本是否有额外校验、压缩或固定区段。

SPT 的 XOR 解密键也必须按作品确认。资料中列出的常见默认参数等效于逐字节 XOR 0xFF，但工具支持非标准键。不要看到 SPTHEADER0 就直接使用默认键。

## HXB 与宽字符

HXB 脚本使用 UTF-16LE 语义，归档中的签名和解密前签名可能不同。工具层能够按文件长度派生 XOR 键并写回文本。实战时要同时记录 UTF-16LE 码元数量、控制指令长度、字符串偏移和最终字体测宽单位。

资源中已经是 UTF-16LE 不等于游戏内部使用 Unicode。程序可能在加载后转换成其它结构，也可能对姓名、对白、选项和历史使用不同的对象。需要在显示调用前确认字符串指针、长度参数和字体路径。

## codeByte、换行与字体

System-NNN 资料特别指出默认文本模式可能使用全宽单元格，ASCII 字节也可能被转换成全宽形式。另一种 codeByte 1 模式使用单字节字符和 ANSI 字体，但只适合目标版本确实支持该配置的情况。

许多作品不会自动换行。写回工具需要根据目标窗口宽度预先插入换行，实战要保存窗口宽度、字体大小、行数、水平间距和垂直间距。预计算换行不能替代测宽验证，尤其不能把 CP932 字节数当作中文字符的像素宽度。

常见设置包括 defaultFont、gothicFontName、minchoFontName、fontSize、nextX、nextY、printX、printY、windowMessageNumber 和 nameLengthMax。init2/*.fxf 存在时，程序可能优先使用加密设置而忽略 init/*.xtx。修改前先通过文件打开或运行时断点确认被读取的那一份。

## # 控制前缀

System-NNN 文本可能使用 # 开头的角色名、姓名替换、Ruby、强调和颜色控制。译文中的普通井号若未经过转义，可能被运行时当成命令。抽取和写回时把控制码作为结构字段保存，回归时检查控制码数量、顺序和参数，不要只比较可见文本。

## SJIS tunneling 与代理字体

CP932 无法表示的译文字符可以通过 SJIS tunneling 进入脚本。工具把无法表示的字符映射到未使用的 CP932 码点，并把映射保存为 sjis_ext.bin。VNTextProxy 在绘制前把这些码点恢复成原字符。这个路线同时要求以下条件成立：

- 输出脚本仍能通过目标程序的 CP932 decoder。
- 代理 DLL 确实被目标进程加载。
- 目标绘制路径经过代理支持的 GDI TextOutA 或 Direct2D ID2D1RenderTarget::DrawText。
- 字体文件在目标进程实际选择的路径上可用，并包含恢复后的字形。
- 测宽与绘制都使用代理能够修正的字符串表示和长度单位。

Direct2D 版本可以进一步尝试字体比例化代理。代理路线属于绘制层适配，不能代替脚本 decoder、历史缓冲和存档序列化的验证。目标程序如果使用自绘位图、私有字库或其它 API，必须回到具体调用链。

## 失败边界

| 现象 | 最后一个成功边界 | 先检查 |
|---|---|---|
| 脚本能写回，游戏仍显示原文 | 输出文件没有被打开，或启动器覆盖了文件 | 文件打开路径、归档优先级和启动链 |
| 日文正常，中文乱码 | CP932 decoder 或代理前的字符分类仍在工作 | decoder 输入、字符串终止和字节步进 |
| 中文正确但缺字 | Unicode 已到达绘制层 | 字体选择、glyph atlas、GetGlyphOutline 或自绘字库 |
| 英文每个字母间距过大 | codeByte 2 全宽单元格仍生效 | codeByte 设置、字体和换行器参数 |
| 文字被截断或崩溃 | 变长文本没有更新表项、容量或控制码 | 字符串表、偏移、NUL、窗口长度和跳转引用 |
| 代理 DLL 无效果 | 进程没有加载代理或调用了其它绘制 API | 模块列表、导入表和最终 draw call |

## 进入自动迭代的条件

只有在目标版本通过完整回归后，才使用 [自动迭代记录](../iteration/README.md) 保存这条路线。报告中要写清 SPT/HXB/NNN 具体格式、加密键、decoder、四类长度、窗口设置、字体、代理或内部补丁、目标文件哈希和失败边界。工具抽取成功或单条对白显示成功都不足以生成引擎兼容记录。

## 本地来源

- [VNTools 固定提交 README](https://raw.githubusercontent.com/abunomaru/VNTools/9134d3196e583a111e7a4afa0604c3b256dc2886/README.md)
- [SystemNNN 上游源码固定提交](https://github.com/tinyan/SystemNNN/tree/78a05053c78b3b80065a9a209c6685a7c60a2e83)
- [SystemNNN 支持工具固定提交](https://github.com/tinyan/systemNNN_support/tree/07aa58cec71cedeeda61344fb9b596a540cb3a53)
- [font_prop 固定提交](https://github.com/louisbui63/font_prop/tree/df7ee6cd83e84e8934c4c24e3f68fe97f2df9d43)
- [VNTranslationTools 多引擎格式矩阵](vntranslationtools-matrix.md)
- [资源输入候选索引中的 System-NNN 标签](../resource-candidates.md#tag-system-nnn)
- [资源输入候选索引中的 DDSystem 标签](../resource-candidates.md#tag-ddsystem)

## 本地来源卡片

- [VNTools README 来源卡片](../source-notes/raw-githubusercontent-com-abunomaru-vntools-9134d3196e583a111e7a4afa0604c3b256dc2886-readme-md.md)
- [SystemNNN 上游来源卡片](../source-notes/github-com-tinyan-systemnnn-tree-78a05053c78b3b80065a9a209c6685a7c60a2e83.md)
- [systemNNN_support 来源卡片](../source-notes/github-com-tinyan-systemnnn-support-tree-07aa58cec71cedeeda61344fb9b596a540cb3a53.md)
- [font_prop 来源卡片](../source-notes/github-com-louisbui63-font-prop-tree-df7ee6cd83e84e8934c4c24e3f68fe97f2df9d43.md)

