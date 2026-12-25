# BGI 实战适配记录

这里汇总 BGI 运行时路线的已验证实战记录。当前证据层级为 **版本级验证**。每条记录都绑定具体游戏、版本或构建标签和目标文件 SHA-256。

使用前先检查目标文件指纹、文本路径和版本条件。记录提供版本级适配路线，多条不同作品或版本重复通过后才显示为候选复用。

## [恋と魔法のティーパーティー -mofmof wonderful days-　体験版 · 1.689.3](../records/bgi-mofmof-wonderful-days-cf831213-2026-12-25-d66956998461.md)

- 验证日期：2026-12-25
- 适配摘要：Keep the BGI UTF-8 text path, preserve the legacy CP932 branch, and keep font selection and glyph fallback fixes version-scoped.
- 匹配条件：Use only after matching the final executable fingerprint, UTF-8 mode, script layout, and the first decoder boundary.
- 目标文件 SHA-256 前缀：b6bd1446b9b8dd4e

