# rUGP

## 识别 RIO 版本和对象

固定游戏构建、主 EXE/DLL、RIO 资源哈希与平台。现有工具路线主要观察初版 DVD《MLA》的 RIO 对象树，并明确存在版本和对象反序列化限制。先用对象类型和实际场景建立映射，不把相似扩展名当成同一结构。

## 区分字符解码和 glyph 映射

从一条对白观察对象树输出、运行时字符串、字符分类、字体选择、GetGlyphOutlineA/W 或私有 glyph lookup、测宽和最后绘制。rUGP glyph index hook 属于字形层。它能说明指定路径怎样请求 glyph，不能证明脚本 decoder 已改成 GBK/UTF-8。

若目标版本使用自定义图集，检查字符索引、advance、缓存和未映射字符行为。文本字节正确、字体能返回 glyph、窗口能排版是三项独立证据。

## 回归范围

测试对白、姓名、选项、历史、日文原文、中文、标点、长文本、字体缺字和不同文本窗口。分别保存对象样本、调用轨迹、字体信息与目标模块哈希。

## 来源

- [rUGP 固定工具路线](../../implementation-notes/legacy-engine-routing.md)
- [rUGP glyph 索引 hook](../../runtime-cases/rugp-glyph-index-hook.md)

