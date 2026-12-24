# SystemNNN 图片覆盖 hook

## 机制

固定来源为 [YuriSizuku/GalgameReverse 的 systemnnn_patch.c](https://github.com/YuriSizuku/GalgameReverse/blob/f464b803ae344b7e09a429786977e0ff10a19be2/project/systemnnn/src/systemnnn_patch.c)。源码自称 SystemNNN localization support。它从配置读取 CPicture_LoadDWQ 的 RVA 和对象成员偏移，inline hook 图片加载函数，再尝试从 png 目录载入同名 PNG，将像素写进游戏创建的 picture 与 mask 缓冲区。

代码对替换图的尺寸与位深有明确条件。一般要求原图与替换图的像素字节数和位深相符，另有 24bpp 到 32bpp 的处理。override_font 和 createfontcharset 出现在文件头的通用 override 配置说明里，但当前检查到的 SystemNNN hook 读取的是图片 RVA/成员偏移，没有看到文本 decoder、文本长度或对话 layout hook。

## 为什么放在运行时资料中

它是运行时图片覆盖案例，可用于已制作成图中文字或 UI 贴图的覆盖方案，不能证明系统对话文本可从 CP932 改成 CP936，也不能表明原版 EXE 的绘字 API 已扩展到中文。

如需翻译文本，另找该 EXE 真正处理字符串的调用链。图像路线成功时也要记录替换图的像素格式、alpha mask、row pitch 和目标 buffer size，并通过实际渲染回归。

## 版本边界

文件内列出几个具体游戏和不同 RVA/成员偏移配置示例。这说明这些 hook 偏移因游戏构建而异，不是所有 SystemNNN 游戏共用一份配置的证据。本项目未取得这些商业目标做独立验证。

