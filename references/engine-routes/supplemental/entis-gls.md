# Entis GLS / Cotopha

## 先分清脚本代际

固定目标 EXE/DLL、引擎版本和 CSX 文件哈希。已有工具资料将字符串区段分为 1.x image 路线与 2.x 到 3.x conststr 路线。确认头字段和区段表后再选择解析器，不能只凭扩展名选择写回方式。

## 文本和运行时追踪

抽取副本并记录字符串索引、偏移、长度、token 和控制指令。确认游戏读取松散脚本、归档成员还是解密缓冲区。以同一条对白跟到运行时对象、decoder、字符步进、测宽、字体和绘制。若已有解密后配置或 glyph hook，要分别记录配置载入与字符到字形的映射。

工具 writer 成功只证明文件结构被写出。变长文本还要检查区段计数、地址引用、脚本跳转、分支、存档和返回地址。

## 回归范围

测试对白、角色名、选项、控制码、换页、长文本、历史重绘、存档和字体缺字。报告中分别记录脚本版本、目标模块哈希、资源路径、四类长度和绘制调用。

## 来源

- [EntisGLS 工具版本路线](../../implementation-notes/legacy-engine-routing.md)
- [Entis GLS 解密与 glyph 个案](../../runtime-cases/entisgls-decrypt-font.md)
- [EntisGLS Tools 固定提交](https://github.com/crskycode/EntisGLS_Tools/tree/ccc67f537f56302fedae91b12ad8eff5ce8b4d62)

