# Hot Soup Processor 与 OpenHSP

## 证据边界

Hot Soup Processor 是通用脚本系统。GARbro 中的 HSP 标签只反映它认可的特定资源格式关联，不表示所有 HSP 游戏共用同一 EXE runtime 或编码。OpenHSP 仓库证明的是公开实现和对应文档的行为。

## 针对 HSP 项目的处理

1. 先检查目标是 HSP source、预编译脚本、packaged runtime 还是自定义 native extension。确定 HSP 版本、编译选项和运行 DLL。
2. 追踪 script file decoder 与 HSP string variable 的边界。查找 ANSI codepage assumptions、外部插件的 char* ABI 和字符串长度返回单位。
3. 有源码时将脚本解码到稳定 Unicode 表示，先明确插件 ABI 的编码。对旧 char* extension 增加显式 UTF-8／UTF-16 边界而不改原内部长度语义。
4. 检查 GUI gadget／画布绘制 API、字体选择、文本测宽与剪裁。老版本 HSP 程序或第三方插件可能仍使用窄 API。
5. 用实际目标版本测试 script、message、button、input、title bar 和 save data。OpenHSP 主线测试不能代替二进制 HSP 游戏的测试。

本页以 [OpenHSP 官方源码与文档](https://github.com/onitama/OpenHSP/tree/3dbb8729dad53ee876fc681696c8fe542698860b)作为线索。由于未验证具体目标游戏的发布 runtime，文档不提供通用 HSP EXE 补丁偏移。
