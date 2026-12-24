# 资源工具与本地化工作流

## 资源工具的使用范围

GARbro、VNTranslationTools、KrkrExtract、KrkrDump、EthornellTools、CatSceneEditor、MajiroTools、YuRISTools、MalieKit、EntisGLS Tools、SiglusExtract、pylivemaker 和其它工具主要用于识别、提取、转换或写回资源。选择工具时记录支持的版本、输入格式、写回能力、维护状态和测试样本。

VNTranslationTools 的传统格式表、格式选择参数和 VNTextProxy 范围集中在 [VNTranslationTools 多引擎格式矩阵](../implementation-notes/vntranslationtools-matrix.md)。它适合建立资源候选和文本排版实验的起点，不能替代目标 EXE/DLL 的运行时证据。

资源工具打开了脚本时，先保存原始文件哈希和字段结构，再确认文本字段的编码、控制码、长度字段和校验方式。重新打包后需要验证归档索引、压缩方式、文件名、签名和游戏启动链。提取器能读出字节只说明资源边界可识别，文本如何进入游戏内部仍需要运行时调用链。

## 格式与运行时的分层

| 观察对象 | 记录内容 | 后续确认 |
|---|---|---|
| 归档格式 | magic、索引、压缩、加密、文件名和偏移 | EXE 或 DLL 的实际打开与解密调用 |
| 脚本文件 | opcode、字符串字段、控制码和长度 | decoder、内部字符串和 VM 步进 |
| 翻译表 | 键、原文指纹、译文、编码和回退 | 目标版本是否按同一键读取 |
| 字体资源 | TTF、图集、字符索引、advance 和 fallback | 实际字体加载、测宽和绘制 |
| 运行时补丁 | hook 地址、参数、结构体、调用约定 | 准确 EXE/DLL 哈希和可重复触发 |

固定源码案例中的 hook_proj、DLL attach、API wrapper 和机器码比较都只归属于记录的作品和构建。将其作为调查线索时，先在目标版本中确认同一个调用边界和数据含义。[运行时补丁案例库](../runtime-cases/README.md)

## 翻译文件的安全改写

JSON、SQLite、Marshal、XML、CSV 和二进制脚本使用对应的数据层解析与写回。保留转义、类型、数组顺序、控制字段、结束标志和未知字段。翻译字符串比原文更长时，检查容量、偏移、索引和所有后续记录。

同一容器若确实混存 CP932 原文和 GBK/UTF-8 译文，按稳定记录键区分来源，再把各记录解成 Unicode。记录级判别需要来自目标资源的真实结构，不能用活动代码页或字节猜测代替来源字段。[混合编码记录指南](../mixed-encoding-records.md)

## 版本记录

每次资源改动至少保存目标 EXE、DLL、资源、字体、工具和翻译表的 SHA-256。把原始目录、修改目录、补丁输出和测试日志分开。对失败项记录最后一个成功边界，方便判断问题发生在资源、decoder、布局、字体还是绘制。

工具和教程的本地来源清单见 [外部资料本地来源索引](source-index.md)。
