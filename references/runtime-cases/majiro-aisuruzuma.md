# Majiro《愛する妻、真理子が隣室で抱かれるまで》字体与窄字节修补

## 证据范围

固定来源是 `yuugiri-ky/GalgameCoding` 提交 `92ab4b03f26bcc3828fbb65103cc18de580b1276` 下 `Majiro/AISURUZUMA/Patch/dllmain.cpp`。项目 README 将该目录标为汉化补丁。这里记录的是固定作品补丁源码，不是 Majiro 所有版本通用的 GBK decoder。没有本项目独立运行该作品，亦没有目标 EXE 哈希。

## 源码实际执行的修改

`DllMain` 在进程 attach 时调用 `InstallPatches()` 和 `InstallHooks()`。`InstallPatches()` 执行以下固定地址操作：

| 目标层 | 源码改动 | 能证明的范围 |
|---|---|---|
| 字体 charset | 在两处固定 VA 将 `LOGFONTA.lfCharSet` 从 `0x80` 改为 `0x01` | 字体选择参数变化，不表示文本 decoder 改码 |
| 字体名 | 将两处日文字体名改写为 `SimHei` | 字形候选变化，仍需检查 fallback 与实际 draw |
| 标点文本 | 将多组固定日文括号/标点 CP932 常量写成其 CP936/GBK 字节序列 | 该作品若干内嵌字符串被逐项替换 |
| 比较立即数 | 将 `0x8175`、`0x8176`、`0x81F1` 等固定立即数换成作者指定 GBK 字节值 | 某些比较/显示常量被调整，需在二进制中验证消费点 |
| 注册表路径 | hook `RegOpenKeyA`、`RegDeleteKeyA`、`RegCreateKeyExA`，将子键名按 CP932 转宽并调用 W API | 注册表子键名转换适配 |
| 消息框 | hook `MessageBoxA`，将文本与标题按 CP932 转宽后调用 `MessageBoxW` | 错误/UI 消息转换，不是对话脚本 decoder |

`MineRegCreateKeyExA` 只显式转换子键名，构造全零 `WCHAR szClass[16]`，调用时也将安全属性参数传为 `NULL`。若将这段代码移植到目标程序，必须按 API 的完整参数语义补齐 wrapper，不能假设它保留原调用的每个行为。

## 代码页、字节宽度与字体的分层

工具头声明了 `CP_SHIFTJIS=932`、`CP_GBK=936`、UTF-8 和宽字符转换函数。补丁所示的固定常量写入与字体设置属于窄字符串/字形兼容层。源码没有展示把所有 Majiro 脚本 decode 成 Unicode、将脚本长度改为 UTF-16 单位或重写测宽函数的完整通路。

确认这款游戏的实际对话渲染需额外追踪脚本解密后的字节缓冲、显示前字符串、长度计算、`GetTextExtentPoint32A/W` 或引擎自有测宽、最终绘制 API。静态字符串替换成功与消息框显示正确，都不证明游戏正文或 Ruby 支持 GBK。

## 目标版本复核

1. 确认该游戏实际加载的 Majiro EXE/DLL 版本、架构、基址与哈希。源码中的 `0x004...` 是 VA 写法，ASLR/模块映像、不同 build 和补丁后的地址都可能不同。
2. 将每条 `PatchWrite` 的原始指令或数据字节与同版本反汇编对照，识别立即数在字符查找、字符串比较还是界面绘制中的用途。
3. 检查 `WideCharToMultiByte(936, ...)` 实际被调用的字符串集及目标缓冲容量。对多于原日文长度的译文测试引用边界、终止符、缓存和历史重绘。
4. 单独触发注册表访问与错误消息，验证 CP932 原文转换；再从对白、姓名、选项、历史和存档跟踪实际正文路径。
5. 检查 `SimHei` 是否由游戏的 A 字符串路径正确解释，glyph advance、baseline、像素宽和换行是否仍匹配。

## 来源

- [AISURUZUMA 补丁 dllmain.cpp](https://github.com/yuugiri-ky/GalgameCoding/blob/92ab4b03f26bcc3828fbb65103cc18de580b1276/Majiro/AISURUZUMA/Patch/dllmain.cpp)
- [AISURUZUMA 项目说明](https://github.com/yuugiri-ky/GalgameCoding/blob/92ab4b03f26bcc3828fbb65103cc18de580b1276/Majiro/AISURUZUMA/README.md)
