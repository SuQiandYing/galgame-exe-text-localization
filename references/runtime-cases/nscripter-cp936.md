# NScripter 社区 CP936 默认代码页补丁

## 具体源码

固定来源为 [YuriSizuku/GalgameReverse 的 nscript_patch.c](https://github.com/YuriSizuku/GalgameReverse/blob/f464b803ae344b7e09a429786977e0ff10a19be2/project/onscripter/src/nscript_patch.c)。注释写的是 NScripter translation support and redirect arc file。它安装针对 Kernel32、User32 与 GDI32 的 IAT hook，并提供 override_cn 文件读取重定向。

## 精确代码页策略

MultiByteToWideChar 和 WideCharToMultiByte hook 只在调用者传入 codepage 0 时改成 936。显式传入 CP932 的路径不变。这区别于把 932 全局重写成 936，也意味着必须找到目标的实际转换调用参数。CreateFontA hook 则无条件选 GB2312_CHARSET 和 simhei，EnumFontFamiliesExA 修改传入 LOGFONT 的 charset。SetWindowTextA 会把窗口标题用 CP936 转成 UTF-16 后调用 SetWindowTextW。

这里的 SetWindowTextA helper 将输出容量写成 sizeof(WCHAR 数组)，单位是字节而 API 要 WCHAR 个数。若输入标题实际超过数组一半的码元数，容量声明可能允许越界写入。对新实现应以数组元素数为容量。源代码的潜在错误不影响它对转换分支和 font hook 的事实描述。

## 不等于 NScripter 全代际支持

该 IAT hook 不修改引擎内部私有的 CP932 decoder 或以 SJIS lead/trail byte 行走的 parser。它没注册 TextOutA/W、GetTextExtentPoint32A/W 或内置脚本 renderer hook。必须确认该游戏调用到被替换的导入项，并追踪 decoder 之前和像素测量之后的路径。

原注释中的单款测试游戏名称在固定源文件中显示为乱码。本项目不凭猜测恢复标题，也没有原版 EXE 独立实测。此页记录的是一套可读的 NScripter 相关 hook 源码机制，不代表 ONScripter 的同名实现或上游支持矩阵。

