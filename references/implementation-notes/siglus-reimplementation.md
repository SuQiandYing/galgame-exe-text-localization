# SiglusEngine 的公开重实现线索

## 证据范围

siglus_rs README 将该项目称为 UK2、AVG32、RealLive 和 SiglusEngine 的非官方 Rust 重实现。固定提交为 2f35771964d44332365dcea6df308482cc07e3b0。源码可帮助理解资源、场景 VM 和消息显示，但不是 VisualArt's 原版 EXE 实现。

## GBK 证据边界

仓库中可见的 GBK／Big5／UTF-8 场景 encoding 测试位于 avg32 子 crate，测试名为 gbk_text_layout_and_sjis_file_name_fallback。不能据此声称 SiglusEngine 的原版运行时有相同的 NLS 开关。Siglus assets 的 GameExe parser 也尝试识别 Shift-JIS、UTF-16LE 和 UTF-8，但这只说明该格式 parser 的实现。

## 使用源码进行维护时

1. 先确认操作的是 siglus_rs 的哪个 engine crate，而非仅凭仓库名称推断。检查 workspace 目标、测试样本的 engine 和 README 支持范围。
2. 对目标引擎的脚本 parser 与 text draw path 逐个追踪。区分 GameExe 配置字符集、场景脚本编码、菜单资源、文件名和内部 String。
3. 如果要新增 GBK 支持，在明确 codec abstraction 中定义不可表示字符及 decode error。连同 token lexer、长度、消息显示、font resolver、history 和存档一起改。
4. 只把 AVG32 的 GBK 测试用于 AVG32 逻辑。为 SiglusEngine 增加独立 fixture 和真实目标场景测试后，才报告该重实现的 Siglus GBK 支持。
5. 对原版 Siglus 游戏仍需取得具体版本和 runtime trace。公开反编译器或 VM 克隆不能推出其 EXE 被改码的方式。

项目声明见 [siglus_rs README](https://github.com/xmoezzz/siglus_rs/blob/2f35771964d44332365dcea6df308482cc07e3b0/README.md#L1-L8)，AVG32 encoding implementation 与测试见 [nls.rs](https://github.com/xmoezzz/siglus_rs/blob/2f35771964d44332365dcea6df308482cc07e3b0/crates/avg32/src/nls.rs#L1-L45) 和 [tests/nls.rs](https://github.com/xmoezzz/siglus_rs/blob/2f35771964d44332365dcea6df308482cc07e3b0/crates/avg32/tests/nls.rs#L1-L78)。
