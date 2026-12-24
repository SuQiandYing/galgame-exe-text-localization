# KiriKiri Z

## 证据范围

这里直接引用 krkrz/krkrz 在固定提交 fd5c4baa6a2ef5978db1bd043634351f48667daf 的源码。它可证明这一公开源码树的默认文本编码、UTF-8 BOM 识别和 Shift_JIS 读取分支，不能证明所有商业 KiriKiri/KAG 游戏及其定制版具有同样行为。GARbro 对封包的支持也不构成运行时证据。

## 源码定位

- base/TextStream.cpp 第 27 至 31 行在 TVP_TEXT_READ_ANSI_MBCS 构建时选择 Shift_JIS，否则选择 UTF-8。
- base/TextStream.cpp 第 150 至 190 行处理 UTF-8 BOM，并按显式 UTF-8 或 Shift_JIS 路径转换到引擎 tjs_char 缓冲区。此分支没有 GBK 选项。
- base/ScriptMgnIntf.cpp 第 374、454 至 456、752 和 782 行显示脚本文本读取使用可设置的默认读取编码。
- PreprocessorDefinitions.md 第 5 至 7 行解释编译选项的 Shift_JIS／UTF-8 行为。

## 针对源码维护者的修改顺序

1. 先验证目标构建确实使用这份 KiriKiri Z 源码版本和对应 TextStream 实现。商业游戏可能是旧 TVP 版本、定制 fork 或只有预编译 runtime。
2. 将译文以 UTF-8 保存，并确认 BOM、无 BOM、混合资源和脚本编译产物如何被识别。若选择 GBK，给 TextStream 明确增加 GBK 解码分支及严格错误报告，不能误用 Shift_JIS 分支。
3. 保持 token 识别与文本转换的次序一致。查找所有 tjs_char 与窄字节往返、序列化、脚本文本编码设置、保存／加载和外部插件接口。
4. 检查字体请求、字形 fallback、Ruby、行宽、行数限制和历史记录。这个 TextStream 源码自身不能证明绘制 API 或字体文件已有中文字形。
5. 对修改后的 runtime 单独编译，跑 UTF-8 BOM／无 BOM、CP932 旧脚本、GBK 译文、无效序列、嵌入 token 和多字节边界用例，再对具体游戏回归。

## 闭源 KiriKiri 游戏

此公开源码可以帮助提出候选点，但必须先从实际 EXE、插件 DLL 与脚本包定位版本及调用链。只替换 scenario 字节或设置当前 ACP 不能修改硬编码 Shift_JIS token 扫描、长度字段和 UI 字体。对版本不明的原版游戏，本目录没有可应用的地址补丁。

来源链接列在段末。源码中的默认编码实现见 [TextStream.cpp](https://github.com/krkrz/krkrz/blob/fd5c4baa6a2ef5978db1bd043634351f48667daf/base/TextStream.cpp#L27-L31)，转换和 BOM 分支见 [同文件](https://github.com/krkrz/krkrz/blob/fd5c4baa6a2ef5978db1bd043634351f48667daf/base/TextStream.cpp#L148-L195)，脚本编码设置见 [ScriptMgnIntf.cpp](https://github.com/krkrz/krkrz/blob/fd5c4baa6a2ef5978db1bd043634351f48667daf/base/ScriptMgnIntf.cpp#L374-L456)。
