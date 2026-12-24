# Silky's / GSIWin 运行时文本路线

## 已有固定程序源码

`yuugiri-ky/GalgameCoding` 固定提交 `92ab4b03f26bcc3828fbb65103cc18de580b1276` 包含《あけいろ怪奇譚》补丁 DLL。它在 `DllMain` 中实际安装 DBCS 常量、脚本读取/复制、字体、静态文本和资源路由补丁。GARbro 的 `Silky's` 标签只提供格式表关联，不代表所有 Silky's 作品都采用 GSIWin 或相同运行时。

查看 [Akeiro 运行时补丁审计](../runtime-cases/silky-gsiwin-akeiro.md) 获取逐项源码行为。证据重点如下：

- 24 个模块 RVA 位置将不同指令形状中的边界立即数写为 `0xFE`。该列表需按目标文件逐处校验。
- 活动脚本补丁改变一处字节寄存器来源并 NOP 重复拷贝代码，同时将脚本输入路由到 `script.chs.arc`。
- 活动字符串表把若干静态 UTF-16 定义编码成 CP936 后替换目标引用。动态引用扫描函数在安装路径内被注释。
- 字体名与 charset 补丁只改变字体选择。活动 `MessageBoxA` hook 实际按 CP932 转换，不能证明消息框识别 CP936，更不能证明对话 runtime 通用支持 GBK。

## 目标作品的追踪

从准确的游戏构建重新确认模块基址、每条指令形状和字符串引用。对文本输入、脚本缓冲、lead/trail 分类、解码/字符步进、测宽/换行、字体/glyph 和最终绘图逐点记录同一条台词。固定 RVA、SimHei 和 `0xFE` 都不是通用模板。若目标作品与记录的 Akeiro 构建不匹配，把资源索引标签当作调查入口并重新定位。

## 来源

- [Akeiro 固定提交源码](https://github.com/yuugiri-ky/GalgameCoding/tree/92ab4b03f26bcc3828fbb65103cc18de580b1276/GSIWin/Akeiro)
- [Akeiro 运行时补丁审计](../runtime-cases/silky-gsiwin-akeiro.md)
