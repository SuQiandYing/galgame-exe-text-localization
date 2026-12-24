# BGI 与 Ethornell 的公开重实现线索

## 证据范围

公开代码证据来自 xmoezzz/ethornell-rs，提交 957c0ee3598bfb794cceabb6de46e218224e7f08。它实现 Ethornell 文件／脚本运行时，不是 BGI 或 Ethornell 商业原版 EXE 的源码，也不能自动证明任一具体游戏可用 GBK。

## 可复核编码层

- ethornell-app/src/text_encoding.rs 定义 Shift-JIS、GBK、UTF-8 编码，并把 system_nls 与 scenario nls 分开设置。scenario encoding 可继承 system encoding，也可显式覆盖。
- 同文件的 configure_vm 把两种编码送入 VM。use_cjk_font 依据编码选择 CJK 字体路径，说明文本代码页和字体选择是关联但独立的运行时状态。
- 该实现含面向文本和资源名的测试。不能把这些测试归给原厂游戏 EXE。

## 复刻源码的实作步骤

1. 解析配置时只接受明确编码标签，未知值立即报错。为系统字符串、剧本字符串、资源名和保存数据分别声明输入编码。
2. 让文本 VM 的原始字节长度和字符串语义保持清楚。添加转换路径时检查 GBK decode/encode 的错误标志、未映射字符、C 字符串 terminator 和大小字段。
3. 对描边、行宽、逐字动画、姓名／选项和历史记录使用内部 Unicode 字符，不从 UTF-8 字节索引直接取下一个视觉字符。
4. 字体 fallback 要针对实际 CJK glyph 覆盖查询。只选择中文字体名并不足够，字体文件路径、动态字体分片和字形缓存也要回归。
5. 对已发布的原版 BGI/Ethornell 游戏另行做版本识别。当前工作区没有原厂 EXE 样本，也没有证实任何 generic EXE patch。

源码中的代码页枚举、配置继承与 VM 注入见 [text_encoding.rs](https://github.com/xmoezzz/ethornell-rs/blob/957c0ee3598bfb794cceabb6de46e218224e7f08/crates/ethornell-app/src/text_encoding.rs#L9-L108)，配置测试见 [同文件](https://github.com/xmoezzz/ethornell-rs/blob/957c0ee3598bfb794cceabb6de46e218224e7f08/crates/ethornell-app/src/text_encoding.rs#L120-L132)，字体 fallback 的接口见 [font_fallback.rs](https://github.com/xmoezzz/ethornell-rs/blob/957c0ee3598bfb794cceabb6de46e218224e7f08/crates/ethornell-render/src/font_fallback.rs#L58-L104)。
