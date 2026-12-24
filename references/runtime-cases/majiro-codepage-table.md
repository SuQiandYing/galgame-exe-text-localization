# Majiro GBK 字符分类表与指令补丁

## 源码范围

固定来源为 [YuriSizuku/GalgameReverse 的 majiro_patch.c](https://github.com/YuriSizuku/GalgameReverse/blob/f464b803ae344b7e09a429786977e0ff10a19be2/project/majiro/src/majiro_patch.c)，v0.2.3。源码标为 Majiro 引擎 localization support，配置含 override_file、override_codepage、codepage=936、override_font、fontname=simhei 与 usegbk。它将外置覆盖/Win32 API 设置交给 WINOVERRIDE，并有另一组针对目标镜像的 usegbk patch。

## 引擎内部修改路径

usegbk 路径先从目标进程映像搜寻原版指令字节，再替换指定的 push immediate。源码注释列出原立即数 0x8175 与 0x8176，写入值 0xA1B8 和 0xA1B9。另有两种带立即数的栈写指令模式，以及名为 sjis_pattern 的大块内嵌字节分类表。找到旧表后，用 gbk_table 的 256 字节数组整块替换。这不是单纯把系统 ACP 改成 936，它还改了 Majiro 原版代码在程序内使用的识别数据。

复现时将每个签名、命中数、每个替换地址的原始字节和新字节单独记录。核实目标版 table 的读者函数及其索引方向，再验证该表实际参与的是字符步进、解码分类还是其它流程。只凭 C 变量名不能确定所有消费者。关注 patch 代码是否在目标版匹配唯一范围，兼容变体有没有漏掉或多处命中。

## 排版仍需单独追踪

配置中的 CP936、字体覆盖和内部 table patch 是三个不同层。显示短句后继续跟到对话宽度计算、行折返、历史、name box、脚本长度字段和保存路径。如果测宽还把所有大于 0x7F 字节都当同一种宽度或缓存仍按原 CP932 单位，显示层仍可能截断或错位。单凭本文件不能报告 UTF-8 支持。

## 目标版本证据

文件自述了几款游戏/版本，但其中部分日文注释在当前原始字节的常规文本解码下显示乱码。本项目只据可读代码收录机制，没有本地 EXE 哈希、签名命中记录或游戏实测。地址和立即数不能复制到另一个 Majiro build。

