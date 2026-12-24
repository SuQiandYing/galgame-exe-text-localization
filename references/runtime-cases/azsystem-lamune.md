# AZ System Lamune v1.0 运行时字节边界 patch

## 指定游戏版本

固定来源为 [YuriSizuku/GalgameReverse 的 lamune_patch.c](https://github.com/YuriSizuku/GalgameReverse/blob/f464b803ae344b7e09a429786977e0ff10a19be2/project/azsystem/src/lamune_patch.c)。源码头标明 lamune.exe v1.0、AZSystem、patch v0.2.2。它不是 AZ System 全系列的共享运行时模块。

## 改动的具体路径

补丁对 GDI CreateFontA 和 EnumFontFamiliesExA 改 GB2312 charset。对游戏内部 CPB/ASB 解压或复制路径装了多个以固定 RVA 和 instruction bytes 连接的 inline hooks。更直接相关的 install_mbcheckhook 将几处 CP932 式判断序列改成对字节与 0x80 比较的判断。代码注释分别将这些位置说明为 multibyte split、显示字节和 log text 的 byte check。

这是程序内部字符边界和显示路径的原位差分，不是用资源读取器回封脚本。多个 call-site 各自承担不同功能。必须分开测试对话、日志文字、姓名以及换行边界。修改一个 lead-byte 比较后，还要检查消费逻辑会不会在行尾、控制符与单字节 ASCII 上读错后继字节。

## 二进制验证

该补丁在 CPB/ASB byte-buffer path 还更改函数入口或拷贝段，因此重定位/调用约定比单独 hook Win32 API 更敏感。目标 EXE 应与 lamune.exe v1.0 的代码段和调用点比对，并校验每个预期旧字节后再写。出现任意一个 call-site 不匹配时，不要继续盲写其余地址。测试长度单位时记录原文和译文在 script bytes、临时缓冲区、字符步进与屏幕像素中的各自计数。

## 证据边界

本项目读取了固定公开补丁源码，没有本地商业 EXE、配套构建产物或运行截图。该源码能证明社区补丁所声明的内部 hook 设计，不能作为所有 AZ System 游戏地址或编码方案的证明。

