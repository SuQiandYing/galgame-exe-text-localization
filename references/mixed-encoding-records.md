# 按文本记录区分 CP932 与译文编码

## 适用场景

一份游戏脚本或资源中同时保留未翻译的 CP932 原文与 GBK/UTF-8 译文，而程序目前只能按一种代码页解释整份文件。可以在文本记录边界上判别来源和编码，让两种输入分别解码，最后进入同一个 Unicode 文本、测量和绘制路径。

这是可选的版本级补丁设计。它不是所有引擎共有的实现，也不意味着本项目已在任何 Softpal 商业 EXE 上实现此方案。已审计的 MAJOKOI 补丁记录 `script_pos`/原文位置映射与显示前字符串替换，没有证据显示它在运行时计算每条原文的 hash。

## 正确的数据路径

```text
原始 CP932 记录 ──按 CP932 解码──┐
                                ├── UTF-16/Unicode 字符串 ──测宽、换行、绘制
译文 GBK/UTF-8 记录 ─按声明编码解码┘
```

不要把“原文 CP932 → GBK → Unicode”当作通用转换链。GBK 无法表示所有假名、日文符号和部分日文字形。原文保持 CP932 字节并直接解码为 Unicode，避免不可逆的中间转换。译文按记录明确标注的 GBK 或 UTF-8 解码。两路只有在 Unicode 内部表示汇合。

## 判别策略

优先在译文表或补丁清单中携带明确的记录状态和 encoding 字段。运行时拿到文本记录后，以稳定记录键查表，并验证字节摘要与所声明的源版本相符。一个记录键可以由资源 ID 与消息序号组成。若只使用文件偏移，需确认插入、删除或回封不会改变它。

当数据格式不能携带 encoding 元数据时，可对有版本绑定的基线记录表保存逐条原文摘要，作为原始 CP932 检测方式：

1. 先按目标解析器的真实规则切出记录原始字节范围。明确是否包含控制 token、终止符和行尾字节。
2. 对应到固定资源版本和稳定记录键。基线可保存原文长度与 SHA-256。不要仅用散列内容作全局键，因为不同记录可以有完全相同的文本。
3. 记录字节与该键的基线摘要相同时，判为该版本的未改 CP932 原文。
4. 译文记录由已知翻译清单或已验证的写入约定声明编码。若补丁清单为译文记录也保存输出摘要，可验证运行时读到的确是预期译文字节。
5. 字节既不匹配基线原文，又没有对应的译文声明时，分类为未知并记录资源、记录键和字节摘要。单纯的 hash mismatch 只证明字节变了，不能证明它就是有效 GBK/UTF-8。不要用启发式猜码页掩盖版本不符、损坏或第三方修改。

可以采用以下控制流作为设计草图：

```text
entry = manifest.lookup(resource_version, record_key)
if entry declares a translation and sha256(raw_record) matches entry.output_hash:
    encoding = entry.translation_encoding  # CP936 or UTF-8
elif entry has an original_hash and sha256(raw_record) matches it:
    encoding = CP932
else:
    report unknown record and stop this record's decode

text = strict_decode(raw_record, encoding)
render_and_measure_as_unicode(text)
```

如果补丁可控制每条记录的生成流程，显式编码标记优先于运行时重新计算 hash。hash 适合检测记录是否与某一基线或产物一致，不能代替身份键、版本校验或编码字段。

## 实施时追踪的边界

- 控制码识别先于文本解码，或按引擎语法逐段处理。记录边界不能简单假设为换行或 NUL。
- 对已分类记录调用明确编码的 decoder。使用严格转换或往返验证，并把错误定位到资源、记录键和字节偏移。
- 字节数、Unicode 码元数、码点数和绘制像素分别记录。送入内部字符串后，测宽、换行、缓存、Ruby、历史、选项和最终绘制必须使用一致的 Unicode 表示。
- 如果旧引擎只能接受窄字节，要追完其字符步进、测宽与绘制消费者，再设计按记录选择的 decoder 或桥接层。简单把两种编码字节拼在一个缓冲区后交给 CP936 API，仍会把原始 CP932 误解。
- 对照测试一条未翻译日文记录与一条中文译文，确保它们在同一场景可同时显示。再测试 CP932 独有字符、GBK 双字节尾字节 `0x5C`、ASCII 控制码、空记录、重复文本、错误字节、长译文和历史重绘。

## 发布和回归

清单需绑定原始资源版本、EXE/DLL 版本和补丁格式版本。每条未翻译原文的摘要来自未经修改的基线。若资源升级、脚本重排或分支补丁替换了原文，重新建立记录映射和摘要，不能把旧摘要表用于新版本。

回归至少覆盖原文不变、单条译文、新旧记录混合、文本长度增加、分支脚本、姓名、选择支、Ruby、历史、存档预览和读档后的重绘。记录分类结果与最终 Unicode 文本，确认未经翻译的日文仍按 CP932 解码，译文按声明编码解码。

相关材料见 [Softpal PAL 运行时路线](implementation-notes/softpal-runtime.md)、[Softpal 固定源码与字符边界个案](runtime-cases/softpal-pal-font-and-boundary.md)和 [编码 API 与长度不变量](encoding-and-win32.md)。
