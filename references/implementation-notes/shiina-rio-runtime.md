# ShiinaRio 运行时文本路线

## 公开的版本个案

`GalgameCoding` 固定提交 `92ab4b03f26bcc3828fbb65103cc18de580b1276` 的《拔作岛2》记录识别目标为 ShiinaRio v2.50。该文是按一款游戏进行的动态分析，不是引擎源码或所有 v2.50 游戏共用的补丁。作者报告需要同时改主 EXE 与 VM 文件 `start.scn` 的 CP932 边界，之后再处理括号和 Ruby 分支。具体追踪表见 [NUKITASHI2 运行时 GBK 个案](../runtime-cases/shiina-rio-nukitashi2.md)。

## 可复核路径

- 主程序资源读取 `sub_405940` 返回缓冲与长度，调用由 `WAR_Open` 完成。此接口用于证实脚本/资源输入和译文替换位置，不是解码器本身。
- 主 EXE 与 `start.scn` 都存在 CP932 双字节范围比较。教程记录将目标上界 `0x9F` 扩到 `0xFE`，并列出脚本中九个 `04 9F 00 00 00` 偏移。需按该 build 的 VM operand 语义重新确认。
- VM 标点分支和 Ruby 查表/跳转路径各自影响显示。普通对白可显示不代表 Ruby、标点、测宽和布局已正确。
- `MessageBoxA` 与注册表路径的 Shift-JIS 转宽处理属于启动/UI 适配，不会改写游戏文本 VM。

## 操作结论

教程写出的 VA 与文件偏移只对所述二进制有效。复现时记录主 EXE、DLL、`start.scn` 哈希并从真实文本重新追踪字节读取、VM 比较、宽度和 draw API。这个个案报告 GBK 字节路线，没有展示 UTF-8 VM decoder。

## 来源

- [NUKITASHI2 固定提交教程](https://github.com/yuugiri-ky/GalgameCoding/blob/92ab4b03f26bcc3828fbb65103cc18de580b1276/ShiinaRio/NUKITASHI2/NUKITASHI2.md)
- [NUKITASHI2 运行时 GBK 个案](../runtime-cases/shiina-rio-nukitashi2.md)
