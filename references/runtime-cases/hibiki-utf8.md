# Hibiki/Yane 单游戏 UTF-8 转换 hook

## 源码与目标

固定来源为 [YuriSizuku/GalgameReverse 的 hibiki_patch.c](https://github.com/YuriSizuku/GalgameReverse/blob/f464b803ae344b7e09a429786977e0ff10a19be2/project/hibiki/src/hibiki_patch.c)。文件自称 Hibiki/Yane v0.1.2，并注明测试于《まほ×ろば》。它是针对该游戏写的 patch，不能直接套在所有 YaneSDK 资源标签或其它构建。

## 活动的转换链

DLL 安装 MultiByteToWideChar 和 WideCharToMultiByte inline hooks，并初始化 WINOVERRIDE。MultiByteToWideChar hook 首先把 codepage 改为 CP_UTF8，然后用 strstr 和 strchr 检查来源字节是否含 storage、引号、.png、.ogg、.ks、.txt 或 .csv 等线索。某些资源路径改回 CP932。注释特别写明剧本行和文件名共用入口，需要保留 CP932 的资源名。WideCharToMultiByte hook 则直接把所有调用的目标 codepage 设为 CP_UTF8。

这是运行时 API 参数替换。它同时影响文件名与文本，依赖内容片段分类，而非明确的文件类型或调用点区分。补丁分别设定两个转换方向，但不会自动把游戏私有 parser、字符步进、绘制长度和自动换行改成 UTF-8 语义。

## 审查这个策略

按真实目标的 UTF-8/CP932 调用路径复测每个分支，包括对话、带引号命令、文件名和对话中出现扩展名的文本。Win32 转换 API 允许输入由显式 cbMultiByte 定界且不带 NUL 结束符。hook 对 lpMultiByteStr 调用 strstr/strchr。因此若目标调用传入非 NUL 终止缓冲区，这类分类读取会越过接口声明的边界。检查实际 caller 后再判断它是否可触发。

另须查明多字节输出的长度与分配容量是否按原 codepage 计算。设置 codepage 不会同步调用方预先询问的字符数、缓存长度、文本行切分、glyph 查询和宽度函数。能显示短句不代表快速跳过、历史、选项及存档序列化都正确。

## 验证状态

补丁源码自述了单游戏样本，但本项目没有《まほ×ろば》原版 EXE、版本哈希和游戏内实测。此页将 API 机制标为源码确认，将商业目标兼容性标为未独立验证。

