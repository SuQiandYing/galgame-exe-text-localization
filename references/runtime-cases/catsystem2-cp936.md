# CatSystem2 CP936 转换 hook 案例

## 源码位置和范围

固定来源为 [regomne/chinesize 的 CatSystem2 hook_proj2](https://github.com/regomne/chinesize/tree/0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f/CatSystem2/hook_proj2)。main.cpp 把 EXE 的 0x26fc93、0x26fca6 各改一字节，并给 kernel32.dll!MultiByteToWideChar 安装 hook。MyMBWC 只在收到 codepage 932 时将参数改为 936，再进入原 API。该源码没有把代码页改成 UTF-8。

同一文件的 CreateFontIndirectA、窗口标题替换和若干内部文本 hook 都处于注释状态，不能列为当前构建的实际行为。TxtSupport.cpp 含有把 UTF-16LE BOM 或 UTF-8 BOM 翻译文件转成指定 codepage 的 CvtToAnsi。此次核对的 main.cpp 没有显示对它的调用点，因此它只证明工具树含有转换函数，不证明当前入口会用 UTF-8 文件填入游戏。

## 对目标版的检查

在自己的 EXE 上重新定位两个指令差分和 MultiByteToWideChar 导入点，确认调用方输入缓冲区确实含 CP936 翻译字节。记录 codepage 改动前后的 UTF-16 单元返回数。试日文原文、简中双字节、ASCII 控制符和无效字节，再检查后续布局和绘字输入。一个 CP932→CP936 hook 不会修复更早发生的 Shift-JIS 双字节扫描，也不修复按 CP932 估算长度的私有 parser。

若目标版实际调用 CvtToAnsi，单独验证转换失败、不可表示字符、输入长度、终止 NUL 和调用者容量。这是一条独立输入路径，不能从 helper 存在推导它已接入。

## 证据结论

这是有 API hook 代码的旧社区补丁源码案例，不是 CatSystem2 上游运行时，也不是任意 CatSystem2 游戏的通用 EXE patch。没有固定目标 EXE 哈希和本地实跑证据的版本仍为未验证。

