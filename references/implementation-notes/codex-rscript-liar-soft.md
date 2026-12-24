# codeX RScript / Liar-soft 工具链路线

## 页面定位

codeX RScript 也被公开工具称为 Liar-soft Engine 或 raiL-soft Engine。固定提交的 gscScriptCompAndDecompiler 和 RaiLTools 都围绕 .gsc 场景脚本工作，并把 .xfl 归档、.lwg 画布和 .wcg 图像作为相邻资源。它们能帮助确认文件结构、字符串表和脚本控制流，不能单独证明某个商业 EXE 的 decoder、字体或绘制调用。

## 快速分流

| 文件或观察 | 进入路线 | 先记录的证据 |
|---|---|---|
| .gsc 场景脚本 | codeX RScript | 文件头、命令区、字符串声明区、字符串定义区、CP932 字符串和 NUL 终止 |
| .xfl 归档 | RaiLTools / GARbro Liar 读取器 | LB\\x01\\x00 魔数、条目表大小、条目数、CP932 名称槽位、偏移和大小 |
| .lwg 画布、.wcg 图像 | RaiLTools | LG\\x01\\x00 魔数、画布条目坐标、WCG 数据和图片标志 |
| 目标程序显示中文失败 | 运行时调用追踪 | 脚本是否真的被加载、decoder、内部字符串、测宽、字体和绘制 API |

## .gsc 的结构线索

RaiLTools 的 GscFile 以大端序读取九个 32 位字段。公开代码把它们解释为文件长度、头长度、命令区长度、字符串声明区长度、字符串定义区长度和四个未知字段。命令区随后直接保存，字符串声明区先跳过 8 字节，再以 32 位值记录字符串累计位置。字符串定义区使用 CP932 字节和单字节 NUL 结尾。

写回时，RaiLTools 重新计算每条字符串的 CP932 字节数、累计偏移、字符串定义区长度和完整文件长度。它保留原命令区，因此这条路线适合先验证字符串表替换和长度变化。字符串引用、命令参数和未知尾部必须以目标样本的差分确认，不能假设所有版本都只有同一种表布局。

CommandTranslator 把命令区按 token 解析。固定源码列出 0x51 作为文本命令，文本参数中的一个值索引 GscFile.Strings。同一提交还识别跳转、条件跳转、图像上下文、背景、精灵、文本和若干算术命令。gscScriptCompAndDecompiler 的文本语法使用 # 表示命令、@ 表示标签、> 表示字符串起点，-1 表示与后续字符串关联。新增对白或改变命令结构时要让反汇编器和编译器一起重建，不能只替换字符串区。

## .xfl、.lwg 和 .wcg

RaiLTools 的 XflArchive 检查 .xfl 的四字节魔数 LB\\x01\\x00。归档头保存条目表大小和条目数。每个条目有 0x20 字节的 CP932 名称槽位，以及相对数据区的偏移和内容大小。这个结构支持新增、提取和替换条目，但名称长度、重复路径和目标程序的排序行为仍需用原始归档校验。

LwgCanvas 检查 .lwg 的 LG\\x01\\x00 魔数，并保存画布宽度、高度、条目数量、坐标、标志、数据偏移、数据大小和 CP932 名称。WCG 图像和遮罩可以作为画布条目，字符串标志属于画布元数据。它是图像合成路线，不能被当成对白文本 decoder。

## 建议操作顺序

1. 对 EXE、实际加载 DLL、.xfl、.gsc、.lwg、.wcg 和字体做 SHA-256，并记录文件头与加载顺序。
2. 用 .gsc 的固定副本做反汇编和无修改重组，比较九个头字段、命令区、字符串声明区、字符串定义区和尾部数据。
3. 先替换一条短 CP932 可表示字符串，确认原版程序实际读取重建文件。再测试变长译文，记录每条字符串新旧字节长度和字符串表偏移。
4. 若新增对白或改动选择、跳转、语音关联，检查命令 token、标签和字符串引用的迁移结果。保留原脚本、反汇编文本、重建脚本和字节差分。
5. 文字已经正确进入程序后，继续跟踪内部表示、四类长度、测宽、换行、字体查询、绘制和历史/存档路径。资源工具成功不能跳过这些步骤。

## 证据边界

gscScriptCompAndDecompiler README 只保证其列出的作品和脚本功能经过测试。RaiLTools README 主要以 Albatross Log 为测试对象，且明确说明库是快速实现。CP932 字符串、命令编号和容器字段属于固定提交的工具实现。它们不能推出其它 codeX 作品、其它版本或原版 EXE 一定使用同样的布局和绘制路径。

## 固定来源

- [codeX RScript 脚本反汇编与重组工具 README](https://github.com/TesterTesterov/gscScriptCompAndDecompiler/blob/b9e29c97429838b9b6ca29861e7a50b4a10c370e/README.md)
- [RaiLTools README](https://github.com/EusthEnoptEron/RaiLTools/blob/cad296272c6f46596ba157eeca83da7180e4ea35c/README.md)
- [RaiLTools GSC 解析与写回](https://github.com/EusthEnoptEron/RaiLTools/blob/cad296272c6f46596ba157eeca83da7180e4ea35c/RailTools/GscFile.cs)
- [RaiLTools GSC 命令翻译器](https://github.com/EusthEnoptEron/RaiLTools/blob/cad296272c6f46596ba157eeca83da7180e4ea35c/RailTools/RScript/CommandTranslator.cs)
- [RaiLTools XFL 归档实现](https://github.com/EusthEnoptEron/RaiLTools/blob/cad296272c6f46596ba157eeca83da7180e4ea35c/RailTools/XflArchive.cs)
- [RaiLTools LWG 画布实现](https://github.com/EusthEnoptEron/RaiLTools/blob/cad296272c6f46596ba157eeca83da7180e4ea35c/RailTools/LwgCanvas.cs)
- [GARbro Liar 读取器项目](https://github.com/morkt/GARbro)

