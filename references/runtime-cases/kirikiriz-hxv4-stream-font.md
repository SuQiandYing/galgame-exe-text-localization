# KiriKiri Z HXv4 流重定向与字体 hook

## 固定来源

来源为 [YuriSizuku/GalgameReverse 的 krkr_hxv4_patch.cpp](https://github.com/YuriSizuku/GalgameReverse/blob/f464b803ae344b7e09a429786977e0ff10a19be2/project/krkr/src/krkr_hxv4_patch.cpp)，固定提交 `f464b803ae344b7e09a429786977e0ff10a19be2`。文件注释列出 HXv4、XP3 重定向和配置文件路线。它是社区补丁源码，未在本项目独立运行对应商业 EXE。

## 活动程序路径

- `TVPCreateStream_hook` 先检查配置的 `override/patch.xp3`，再按输入路径是否包含 `.xp3/` 组成 `patch.xp3>entry` 的新流名。只有重定向路径存在时才调用原 stream function。该路径改的是 KiriKiri 的虚拟文件流选择，不能单独证明脚本解码器接受 UTF-8/GBK。
- `V2Link_hook`、`GetProcAddress_hook` 和 `LoadLibraryW_hook` 通过 MinHook/自定义搜索安装流、字体和模块相关 hook。源码还搜索并 patch `KrkrSign::VerifierImpl`，这属于该补丁的签名/加载兼容路径。
- 配置字段含 `charset`、`fontname` 和 `fontpath`。`EnumFontFamiliesExW_hook` 的回调与 `CreateFontIndirectW_hook` 会在配置 charset 非零时改 `LOGFONTW.lfCharSet`，在配置 fontname 非空时替换字体名。fontpath 则调用 `AddFontResourceW`。
- `charset=134` 只是 Windows `GB2312_CHARSET` 的字体选择值。该源码没有将 KAG/TJS 文本 decoder 改为 CP936，也没有把文本 buffer 从窄 API 转成 UTF-16。源码中的 `WideCharToMultiByte(CP_UTF8, ...)` 只用于日志格式化的宽字符串到 UTF-8 输出。

## 目标验证

应先证明 `TVPCreateStream` 返回的 patch XP3 真的被 TJS/KAG loader 读取，再独立跟踪 `.ks`/TJS 字符串到 KiriKiri Unicode 对象、layout、font fallback 和 draw。不要把 XP3 覆盖成功、字体 hook 命中或日志 UTF-8 当成对话 decoder 改码。

