# Majiro 运行时文字与动态替换路线

## 证据边界

本页把三种材料分开使用。GARbro 的 `MajiroArcV1/2/3` 和 `MajiroObj` 记录只用于识别归档和对象格式。YuriSizuku 的 Majiro v3 动态分析文章给出单一构建的调试方法和示例地址。项目中的 `majiro-codepage-table.md` 与 `majiro-winterpolaris.md` 是固定作品补丁源码审计。它们都不能推出所有 Majiro EXE 共用一套 decoder 或偏移。

## 程序文字可能经过的边界

典型调查链是 `scenario.arc` 或 loose MJO → MJO 头/块读取 → 解密后的脚本缓冲区 → opcode/字符串解释 → 当前显示文本 → 字符步进与控制 token → 测宽/换行 → 字体和绘制。MJO 的脚本地址、对象名、字符串指针和显示缓冲区是不同对象，不能将归档内 offset 直接当作屏幕文字地址。

第三方 reader 资料显示 Majiro 对象包含 typed u16 opcode，文本 opcode、过程边界、页面/等待控制和 name/choice 字符串需要分开处理。程序级核验必须从目标版本实际的 opcode 表、操作数大小和调用栈开始。

## 动态定位顺序

1. 记录目标 EXE/DLL 的 SHA-256、PE 位数、image base 和实际加载模块。确认启动器是否替换或代理了主程序。
2. 在固定场景中先 hook 或观察文件 I/O。文章示例通过静态链接的 `fopen`/`fread` 记录 `scenario.arc` 文件名、读取 offset、size 和返回地址，从而区分索引读取与 MJO 内容读取。静态 CRT 地址只能作为该示例的搜索线索。
3. 从 MJO 载入函数返回值核对脚本名称、解密缓冲区指针和长度。记录解密前后哈希或首尾字节，避免把压缩/密文缓冲误当成文本。
4. 在显示前函数、文本推进函数和预显示函数分别观察当前文本指针。把当前 MJO 中的地址差、name/正文状态和控制 token 写入日志，再决定是否以地址差作为译文索引。
5. 继续追到测宽、换行、字体查找和绘字。若显示 API 收到 UTF-16，仍要向上追查原始 CP932/私有表解码。若显示 API 收到窄字节，记录明确 code page、显式长度和字符分类。

## 译文替换路线

固定作品案例使用过三种不同思路。其一是在脚本文本读取或显示前以 MJO 地址索引译文。其二是改写引擎内嵌的 SJIS 字符分类表或立即数字节，使指定中文承载空间通过旧字符步进。其三是把译文转成 GB2312/CP936 后写回窄字节显示缓冲区。三种路线都要求控制码、NUL、容量、索引、历史和重绘同时成立。

不应把 `CreateFontIndirectA` charset 改动当成 decoder 修改。Majiro 个案里字体 hook、字符分类表和文本替换分别位于不同路径。`TextOutA` 的字符数若按“一个中文字两个字节”硬编码，遇到 ASCII、控制码、UTF-8 或不同尾字节都可能错位。

## 固定源码案例中的已知缺口

- Winter Polaris 实验按 MJO 地址查找 `.ftexts`，但当前源码没有把找到的 white/translation node 复制到显示缓冲区，`TextOutA_hook` 也未出现在安装表。该页是失败/未接通案例。
- 另一个字符分类表案例只证明某个版本的内嵌表和立即数可被替换，不能证明其它 V1/V2/V3 构建使用相同表。
- 动态分析文章中的 C/DLL 示例将 UTF-8 翻译文件转成 GB2312 写回。若目标缓冲区容量、返回长度或后续测宽仍按原字符串处理，必须先修改拥有这些字段的路径。

另有 [AISURUZUMA 固定作品补丁](../runtime-cases/majiro-aisuruzuma.md)，从安装路径核验字体、若干 CP936 标点常量以及注册表/消息框转换。它没有展示通用脚本 decoder 的整体重写。Winter Polaris 和 AISURUZUMA 是不同作品的两个证据链，不能拼接成一份跨作品补丁。

## 验收矩阵

- 日文原文、ASCII 控制 token、姓名、正文、选项、历史和回想均能从同一场景重放。
- 译文同时记录源字节、解码结果、内部长度、脚本 offset、测量像素和绘制计数。
- 测试 CP932、CP936/GBK、UTF-8 和非法序列的边界，不把一个可见汉字当作代码页证明。
- 长译文、NUL、换页、等待、Ruby、自动播放、快速跳过和存档重载不覆盖后续脚本对象。
- 任何固定 RVA 只在目标哈希匹配时应用，并保留原件、差分和回滚。

## 来源

- [Majiro v3 动态汉化分析](https://blog.schnee.moe/posts/GalgameReverse6/)
- [GalgameReverse 固定提交](https://github.com/YuriSizuku/GalgameReverse/tree/f464b803ae344b7e09a429786977e0ff10a19be2)
- [Majiro GBK 字符分类表案例](../runtime-cases/majiro-codepage-table.md)
- [Winter Polaris 动态替换实验](../runtime-cases/majiro-winterpolaris.md)
- [MeguLit Majiro profile](https://github.com/ilynthn/MeguLit/blob/24523580a76f225ae1be14a30c8a8346650efc7c/core/profiles/engines/majiro.cjs)
