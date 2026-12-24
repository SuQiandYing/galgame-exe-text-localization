# KiriKiri 单游戏 SDHime CP936 patch

## 源码范围

固定来源为 [YuriSizuku/GalgameReverse 的 sdhime_patch.c](https://github.com/YuriSizuku/GalgameReverse/blob/f464b803ae344b7e09a429786977e0ff10a19be2/project/krkr/src/sdhime_patch.c)。源码写明 v0.1，针对 SdHime 游戏；用途是更改 locale 和重定向 patch path。它不是 KiriKiri Z 上游的 UTF-8 功能说明。

## 目标路径

它通过 IAT hook 把 MultiByteToWideChar 和 WideCharToMultiByte 的 codepage 固定为 936，并 hook IsDBCSLeadByte，让 0x80 以上首字节都返回 TRUE。CreateFontIndirectA 会选 GB2312_CHARSET 和 simhei。另在固定地址 0x6A8C68 写入 CreateFileW_hook，试图把文件名开头是 patch 的项目改写为 _chs.xp3 后加载。

这是一套对指定游戏窄 API 和补丁资源路径动手的方案。lead-byte 判断没有根据 codepage 校验合法区间，只将大于 0x80 归为 lead；必须核查 parser 如何消费后一个字节。全局将转换 API 固定为 936 也可能覆盖非文本资源/路径调用。测试文件名、脚本流、历史与引擎测宽要分别观测。

## 适用边界

源码中没有 KiriKiri Z TextStream UTF-8 模式的证据，也没有对 XP3 脚本内部 token 的完整改写说明。不能把这份社区单游戏 DLL hook 与开源 KiriKiri Z、ONScripter 或任意 KiriKiri 游戏合并成一个通用方案。当前项目未取得其原版目标 EXE 独立运行。

