# CMVS／CVNS 的公开重实现线索

## 证据范围

Shizuku-in/cmvs-rs 是 Purple SOFTWARE CMVS/CVNS 的 Rust 重实现，固定提交 7887d98425ad15e22f993111d293fbc7a41ab54。它能说明该替代运行时如何处理文本编码，不证明原版 CMVS EXE 本身接受 UTF-8 或 GBK。仓库的资源和补丁工具也不等于原版 EXE 修改。

## 编码入口

crates/cmvs-font/src/text_codec.rs 的 TextEncoding 枚举包含 shift-jis、gbk、utf-8。decode 与 encode 在公共文本 codec 层集中处理，游戏目录 encoding.txt 可以显式指定模式。源码还实现启发式 detect_game，但 ASCII 或混合内容可能不唯一，适配新游戏时应先用确定性配置而不是把猜测当事实。

## 重实现时的调用链

1. 在数据文件打开处读出配置，再将一个明确定义的 Encoding 传入脚本 VM、消息布局、文本资源名与字体层。
2. 把 script control token 与普通文字拆开识别。不要对含嵌入 token 的字节串做整块 GBK／UTF-8 转换而破坏命令边界。
3. 同步修正字符迭代、全角／半角逻辑、行宽、分页、Ruby、配置文本、存档文本和 patch importer。一个 codec helper 正确并不代表这些 caller 都正确。
4. 为 Shift-JIS、GBK、UTF-8 分别测试真实日文与简中样本，检查 invalid bytes、fallback 和 U+FFFD 处理。
5. 若想将此工作迁移为原版 EXE 补丁，重新跟踪对应商业游戏具体版本的解析和绘图。不能把 Rust CLI 的 --text-encoding 参数写成原版 EXE 功能。

直接证据在 [text_codec.rs 的编解码类型与函数](https://github.com/Shizuku-in/cmvs-rs/blob/7887d98425ad15e22f993111d293fbc7a41ab54/crates/cmvs-font/src/text_codec.rs#L1-L42)、[encoding.txt 和探测路径](https://github.com/Shizuku-in/cmvs-rs/blob/7887d98425ad15e22f993111d293fbc7a41ab54/crates/cmvs-font/src/text_codec.rs#L228-L342) 与 [该模块的测试](https://github.com/Shizuku-in/cmvs-rs/blob/7887d98425ad15e22f993111d293fbc7a41ab54/crates/cmvs-font/src/text_codec.rs#L350-L435)。
