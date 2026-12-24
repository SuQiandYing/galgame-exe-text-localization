# LiveMaker 旧版 CP932 剧本与 JIS 字形替换

## 适用范围与直接结论

当前公开资料提供一条可复查的 LiveMaker 剧本汉化路线，但它没有证明商业 LiveMaker EXE 可以直接加载 GBK 或 UTF-8 台词。社区教程把翻译表存成 UTF-8，再由工具编译回 LiveMaker LSB。pylivemaker 的格式定义明确将 LSB 字符建模为 CP932 字符，写回时也按 CP932 编码。UTF-8 CSV 是编辑介面的文件编码，不是游戏内字符串编码。

因此这条路线维持游戏原有的 CP932 字节和字符边界。要显示常用简体字，教程使用 JIS 替换映射：把译文中的汉字映射到目标游戏原文没有占用的 CP932/JIS 字符编码，再让运行时所选字体在这些代码点显示对应中文字形。它不把整个 EXE 改成 GBK/UTF-8，也不会让原版 CP932 解析器自动支持任意 Unicode。

社区教程把 lmpatch 生成的输出称为新 exe。pylivemaker 源码说明此命令是重建 LiveMaker 归档，目标归档可以是可执行文件。它改写容器中的 LSB/资源，不等于修改 EXE 的字符串 API、ACP 或解码器。

## 逐版本确认对象与字体

1. 用目标发行版的 EXE 和所有分割归档做干净副本，记录哈希和启动时实际装载的模块。确认文件的确是 LiveMaker，检查工具是否识别当前版本，不能仅凭 EXE 扩展名定案。
2. 选一个可重复触发的消息，从 LSB、关联文本块和场景过程记录原始 bytes、控制项、样式引用和消息 ID。先用原文无修改导出/写回一份，比较归档和游戏行为。
3. 检查 LSB 字体表或文本样式，确认该游戏实际请求的字体族及每个 decorator 的字形样式。社区教程报告部分游戏默认用 MS Gothic，但目标文件中的 font/style table 与运行时实际加载字体才是本游戏的证据。
4. 对启动时进程的字体请求或当前字体文件做确认，再选字体替换/字体代理路径。Locale Emulator 只影响依赖本地代码页或 locale 的部分 Windows API，不会把 LSB 内的 CP932 转成 UTF-8。

## 工具往返与文本字段

pylivemaker 的 extractcsv/insertcsv 提供 UTF-8、UTF-8-SIG 和 CP932 的 CSV 文件编码选项。选项只控制 CSV 文件如何读取和写出。LSB 内部字符仍需通过 CP932 编码；不能表示为 CP932 的新字符会在写回阶段失败。

一个可复验的对话工作流如下，命令在游戏副本目录或副本工作目录运行：

    py -m pip install pylivemaker
    lmlsb extractcsv --encoding=utf-8-sig 00000033.lsb 00000033.csv
    lmlsb insertcsv --encoding=utf-8-sig 00000033.lsb 00000033.csv
    lmpatch game.exe 00000033.lsb

先在原始 CSV 副本做 no-change roundtrip。教程演示中需要把第三列译文写回 CSV，再运行 insertcsv；正式操作前核对你安装版本的 lmlsb --help 与输出目标行为。上游说明指出 extractcsv 与 insertcsv 会丢失格式标签。若该游戏的对话依赖字体装饰、Ruby 或 LNS tags，改用保留格式字段的 LNS extract/insert 路线，并验证标签和 decorator 数量。

## JIS 替换映射与碰撞检查

1. 建立单独的 mapping 文件，列出每个中文源字符、承载它的 CP932/JIS 目标字符、目标字节、字体 glyph 和全部受影响的脚本文件。每条映射必须可逆或在译文 manifest 中保存明确的反向关系。
2. 扫描该作品的所有原始剧本、姓名、选项、历史文案和 UI 字串。只有目标码点确实未被原文用作语义内容时才可借用。候选字一旦在原文出现，就不能复用成译文占位符。
3. 在翻译表中先编码中文到 mapping 指定的 CP932 字符，然后用相同字段映射写入 LSB。译文导入前后对 control code、voice、speaker、Ruby、message ID 和行顺序做结构化比较。
4. 生成与映射完全一致的字体。对每个承载码点替换或绑定中文字形，并保留该槽位的 advance width、baseline、bearing、描边和字体 style。映射表的字节存在与字体 glyph 存在分别校验。
5. 在原字体和替换字体下试跑短句、长句、标点、姓名和选项。CP932 单字符边界仍然成立，不代表行宽、换行、裁切、Ruby 注音和字间距正确。

教程建议先做简繁转换以扩大候选 JIS 字符池。该步骤改变译文内容，不是编码必要条件。项目如采用简繁转换，需另存语言学转换记录，确认转义、专名和成语没有被错误改写，且所有目标字符有可验证的映射。

## 运行时字体注入边界

LiveMaker 汉化教程列出替换 MS Gothic 字形和 UniversalInjectorFramework 字体替换两种路线。字体注入发生在字体选择/字形路径，不修改 LSB 解码，也不等于 DLL 代理已将 TextOutA 改成 TextOutW。核验游戏实际调用的字体 API、字形缓存和窗口宽度后再采用。

如果目标是把旧版 LiveMaker 真正改成 UTF-8/Unicode runtime，需要找到该版本实际 decoder、字符扫描、layout/measure、font map 和 draw call，并在同一个版本中改通。当前上述 LiveMaker 社区教程和 pylivemaker 资料没有提供可直接套用的通用 EXE patch、CP936 开关或 UTF-8 A/W API hook；因此本文不列固定偏移，也不把 JIS tunnel 包装成 GBK。

## 验收

- 原始 CP932 日文、脚本命令、Ruby、语音 ID 和历史记录在 no-change roundtrip 后工作。
- 每个映射的 source character、LSB CP932 bytes 与实际字体 glyph 一一对应，且没有和原游戏文字发生冲突。
- UTF-8-SIG CSV 的编辑字节、导入工具的 CSV 选项和最终 LSB CP932 字节分别保存证据。
- 对话、名字、选择项、CG 回想、自动播放、快进、存档和语言文件均检查字体与排版。
- 失败能区分 CSV 读取、CP932 编码、LSB 写回、字体载入、glyph 缺失与布局溢出。

## 可核查来源

- [LiveMaker 游戏汉化教程](https://github.com/CyanidEEEEE/Livemaker-chinese-tl/blob/a64e4b6259f2424440c2b02645bb6b83ca1f1159/README.md) 给出 UTF-8-SIG CSV、JIS 注入、字体替换和 Locale Emulator 这条社区流程。本文保留其步骤，同时把 CSV 文件编码和 LSB/runtime 编码区分开。
- [pylivemaker LSB 字符类型](https://github.com/pmrowla/pylivemaker/blob/23a89395d2d30533bcf9bac79b2c2135b31d69d1/src/livemaker/lsb/core.py#L125-L132) 将脚本字符串定义为 CP932，内部对象使用 Python Unicode。
- [pylivemaker TWdChar](https://github.com/pmrowla/pylivemaker/blob/23a89395d2d30533bcf9bac79b2c2135b31d69d1/src/livemaker/lsb/novel.py#L216-L248) 逐个对 CP932 字符解码和编码，并描述 LiveNovel script 的 glyph runs。
- [extractcsv 实现和选项](https://github.com/pmrowla/pylivemaker/blob/23a89395d2d30533bcf9bac79b2c2135b31d69d1/src/livemaker/cli/lmlsb.py#L1122-L1187) 与 [insertcsv 实现和选项](https://github.com/pmrowla/pylivemaker/blob/23a89395d2d30533bcf9bac79b2c2135b31d69d1/src/livemaker/cli/lmlsb.py#L1222-L1281) 说明 CSV 外层编码参数和 LSB 写回是两个边界，并指出 CSV 简化路线会丢格式标签。
- [lmpatch 命令](https://github.com/pmrowla/pylivemaker/blob/23a89395d2d30533bcf9bac79b2c2135b31d69d1/src/livemaker/cli/lmpatch.py#L46-L64) 描述对现有 LiveMaker 归档替换 LSB 文件的行为。
