# CatSystem2 的 UTF-8 运行时移植案例

## 证据与适用范围

公开记录来自 TriggersTools.CatSystem2 wiki 的 Case 3: Grisaia no Kajitsu UTF8 transplant (2nd attempt)。该页标为进行中。作者记录涉及《灰色的果实》英文版、Happiness 2! Sakura Celebration 日文版 CatSystem2 2.7.1.90 和 Nekopara Vol.3 英文版 CatSystem2 2.7.1.76。案例记录的是版本特定的 CatSystem2 引擎移植，不是对任意日文 EXE 写入一个 GBK 标志，也不是 CatSystem2 原厂通用补丁。

案例作者描述约 2010 年前后的编码边界变化。较旧版本假定剧本和文本是 Shift_JIS。较新的版本改为与 locale 无关的读写并采用 Windows Unicode wchar_t 接口，许多配置或文本文件使用 UTF-8。来源称较新版本可支持多种 locale，但没有给出可外推到所有 CatSystem2 版本的准确版本分界。按游戏实际带的 cs2.exe、cs2confx.dll 及存在时的 emotedriver.dll 建立版本矩阵后再选择路径。

## 先查引擎是否有原生 UTF-8 路径

1. 记录每个运行模块的版本资源、SHA-256 和 PE 架构。检查启动器是否先加载另一份 cs2.exe，并用进程模块列表确认实际映像路径。只看游戏目录里的文件名不够。
2. 若目标引擎已是支持 Unicode/UTF-8 的版本，先复制一份原始场景和一份小型译文，分别测试它的脚本类型、编码元数据、字体配置与启动设置。不要先跨版本换引擎。
3. 若目标是旧版 CP932 运行时，记录它读取 .fes、场景、配置、资源名和字体的实际路径。单把脚本文件重新保存为 UTF-8 不会更新旧版解码器、绘制对象类型或布局。
4. 若确需移植到较新引擎，把执行文件与配套 DLL、脚本 VM、配置、字体索引和场景资源作为一个版本组处理。公开案例报告中间件和二进制 KCS 脚本可能跨版本不兼容，旧/新 .int 资源组混用可能崩溃。先在隔离副本验证启动、标题、存档和每个场景，不将一次成功等同于所有游戏都可自动迁移。

## 前端脚本的字符串对象与显示层

案例给出的关键差异是前端脚本中的显示字符串对象类型。STRING、LOGSTRING 和 NVSTRING 是 Shift_JIS 路线。带数字 8 的 STRING8、LOGSTRING8 和 NVSTRING8 用于 UTF-8 文本绘制。先反编译实际 .fes，找出姓名、主对话、历史和其他消息框使用的对象，再按目标 runtime 的脚本语法及编译器重建。

对象类型只回答文本绘制如何解释输入。仍需沿运行时确认下列阶段：

    fes/cst 字节 → locale/encoding 选择 → 字符串对象 → #STRLAYOUT → 字体索引 → 测宽/换行 → 绘制与历史记录

逐个比对源码或反编译输出中的读取编码、字符串对象编号、脚本内长度单位和绘制调用。对 UTF-8 字节字符串，不能沿用 CP932 双字节步进器。对宽字符接口不能把 UTF-8 byte count 当作 UTF-16 code unit count。为消息、姓名、历史记录和选项分别留存输入字节、解码 Unicode、内部长度与屏幕宽度。

#STRLAYOUT 是消息和姓名绘制的布局入口之一。案例展示 fontind 选用字体索引和 TTF，或 font 使用默认字体，并强调 fixedstr 0 对可变长布局的重要性。原项目中的实际值要从目标游戏确认，不能复制别的作品的常量。改编码后应检查字距、左右边距、缩进、固定长度字符串、自动换行、裁切、Ruby、文本速度和姓名框。

## 配置与编译边界

案例提到 *.xml、*.csv、language*.txt 采用 UTF-8，XML 声明也需与实际字节编码一致。startup.xml 的语言列表、GameDef.xml、Adv.xml 和 FES 全局变量共同影响启动与语言选择。作者对 <script><encoding>utf8</encoding></script> 究竟应放入 Adv.xml 的哪个层级仍标作未确认，因此应在具体版本的 schema 或已运行样本中验证后再写入。

本地化 CSTL 场景时，案例先从 CST 场景脚本的 input region 组织名称和消息条目，再添加 locale 译文。须维持消息顺序和原场景身份，保留控制文本、输入边界及结束标志，只替换对应消息字段。语言表顺序与 startup.xml 索引关系在来源页也未被充分论证，交付时使用实际游戏的选择菜单逐项核对。

案例指出编译工具可能使用 Shift_JIS 或 locale-dependent 文件 I/O。单独验证 fes.exe、mc.exe 与项目脚本的读写模式。若文本输入 UTF-8 但工具先按 locale 解码或输出 CP932，先修正或配置工具链，不能因反编译器能输出 UTF-8 就认定游戏 runtime 会读 UTF-8。CatSystem2 工具仓库中的 CatDecompiler -utf8 是工具输出编码选项，证据仅限于导出工具。

字体文件和绘制路径要独立验收。确认游戏实际载入哪一套 TTF、font.int 与 FES fontind，对常用简体字逐字验证实际字体覆盖。选择到 CJK 字体并不保证 runtime 把新字符放进字体索引，也不保证姓名、历史等字符串对象共享同一 fallback 和行宽算法。

## 分阶段实测与失败定位

在一个可以重复触发的消息上逐步测试：

1. ASCII 与控制码往返，确认剧本能编译和进入目标场景。
2. CP932 日文基线，检查旧场景未被新的 UTF-8 路径误读。
3. UTF-8 简中短句和长句，检查译文解码、STRING8 路径、字体索引、行宽、换行、裁切及逐字显示。
4. 姓名、历史、快速跳过、自动播放、选项、回想、存档重载与系统设置。
5. 故意加入无效 UTF-8 和不可表示字符，确认编译器或运行时报告具体失败，而不是静默写入问号或错位文本。

每一步记录目标 EXE/DLL 哈希、场景文件哈希、最小文本样本和最后一个成功边界。若项目只换成新 runtime 后能开机但姓名窗或某条 .kcs 场景崩溃，将其标为跨版本兼容性缺口，不要继续批量覆盖所有二进制脚本。

## 来源与证据边界

- [Case 3: Grisaia no Kajitsu UTF8 transplant (2nd attempt)](https://github.com/trigger-segfault/TriggersTools.CatSystem2.wiki/blob/35a34b9f43484721a7d662a6889b6d4c5aa01f68/Case-3%3A-Grisaia-no-Kajitsu-UTF8-transplant.md) 是进行中的单案例记录。它用于核对 UTF-8 对象、文件配置和版本移植路线，不构成原版 CatSystem2 的完整内部 API 文档。
- [Engine Transplants](https://github.com/trigger-segfault/TriggersTools.CatSystem2.wiki/blob/35a34b9f43484721a7d662a6889b6d4c5aa01f68/Engine-Transplants.md) 总结多个移植案例与失败点。本文未采用与编码绘制无关的内容。
- [TriggersTools.CatSystem2 源码](https://github.com/trigger-segfault/TriggersTools.CatSystem2/tree/47fdcb605c16a5d93a97cb2894684326f21885c8) 中 CatDecompiler 的 -utf8 参数描述反编译文本的输出编码，不证明 commercial cs2.exe 的运行时转换行为。
- [FelineSystem2](https://github.com/kokseen1/FelineSystem2) 的 README 记录 KIF 归档解密、CatScene 递归下降解析和资源表。它补充输入层结构，适合确认脚本样本和文件边界。
- [KatzeSystem2](https://github.com/Alphaly2K/KatzeSystem2) 的 README 记录 CatSystem2 2.6.1.90 的脚本检查、KCS 调用统计和 C ABI。它可用于比较公开重实现中的对象边界，目标商业 EXE 的 decoder、长度、字体和绘制仍需实际观察。
- [资源输入候选索引中的 CatSystem2 标签](../resource-candidates.md#tag-catsystem2) 仅用于资源候选识别。针对实际 EXE 的执行模块、编码对象、字体和调用栈仍需独立核对。
