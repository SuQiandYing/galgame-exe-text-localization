# YU-RIS 与 yuris-kernel

## 证据范围

NotFaceGUI/yuris-kernel 固定提交 c7bac2ef231fdec8e0d2b7bdab0431a046457832，是 Yu-RIS runtime 的公开重实现／补丁工具项目。README 明确区分资源翻译功能与 executable injection。它不能用于声称原版游戏 EXE 已被改码。

## 该重实现的实际文本路线

固定提交的 README 报告覆盖官方 Yu-RIS BETA 2/3/4（0.255–0.495）与 5xx（0.500–0.555），并列出来自具体商品样本的兼容范围。该范围属于 yuris-kernel 对 Yu-RIS 数据和行为的重实现，不等同于每个出厂 EXE 的能力。这个边界使它能当作编码/绘字调用模型和所列样本的对照代码；要证明商品 EXE 行为，仍需逐版本命中实际函数。

README 把 --patch 的文本选择列为七种：original/CP932、gbk、big5、cp949、cp1252、utf8 和 tunnel。用这些枚举时，应记录准确的版本支持矩阵、启动参数和实际生效的 codec。

该实现另外提供以下数据与绘字路径：

1. --patch 指向 loose ysbin 补丁文件，README 说明 loose 数据在 pack 之前覆盖。该模式由 yuris-kernel 自己的 loader 选择数据。
2. --translate 配合 translate.json 做人物名、选择、UI 常量与正文的运行时替换；译文由当前 patch codec 处理，不回写游戏 YPF。GBK 文本来自 --patch gbk 和松散 ysbin 数据。
3. tunnel 为 SJIS 扩展映射，需要游戏目录的 sjis_ext.bin。它让译文字符经有限映射进入 CP932 载体及附加映射表。记录每个占用代码点、载体字节、字体 glyph 和 advance，扩充前先扫描原始脚本，防止覆盖日文。
4. hook.ini + TTF 是 yuris-kernel 内部强制替换 FONT 请求的路径，承载码点/glyph 转换。这一 hook.ini 配置的是 interpreter 字体路径。
5. v555 读取 config.sd 中的语言号并选择 scenario/、sc_cn_scenario/ 或 sc_tw_scenario/。README 把该路径列为 runtime 自带 multilingual 数据，语言号和 GBK/Big5 的选择要按目标存档与场景目录复核。

README 的限制项写明 exe/DLL injection patch 与自动 YPF 写回均未实现；patch font、loose ysbin 和 translate.json 都运行在兼容 interpreter 的覆盖机制内。由此可复核出一条完整但适用范围明确的流程：确定商品版本与 interpreter 支持矩阵，识别该版 script/archive 布局，记录活动 patch codec，依对应路线建立译文与字符映射，确认字体与测宽结果，再回到游戏哈希匹配的原生 EXE 对照同一条文本调用链。

## 证据分级

每条来自 README 的编码行为保留提交号和版本范围。auto 只是该 interpreter 按 codecs.json、sjis_ext.bin 和工具签名识别编码的功能，不能作为商品 EXE 的自动检测证据。v555 multilingual 目录路径和 legacy gbk/translate 路径分别记录，避免把翻译插件与游戏自身语言包混成一种输入。

路线种类、商品版本范围与功能边界见 [README English](https://github.com/NotFaceGUI/yuris-kernel/blob/c7bac2ef231fdec8e0d2b7bdab0431a046457832/README.en.md#L38-L53)，编码选项与每条处理路线见 [Text encoding](https://github.com/NotFaceGUI/yuris-kernel/blob/c7bac2ef231fdec8e0d2b7bdab0431a046457832/README.en.md#L193-L215)。
