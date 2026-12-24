# LiveMaker aikimi.exe 程序补丁源码

## 目标和活动代码

固定来源为 [YuriSizuku/GalgameReverse 的 aikimi_patch.c](https://github.com/YuriSizuku/GalgameReverse/blob/f464b803ae344b7e09a429786977e0ff10a19be2/project/livemaker/src/aikimi_patch.c)。文件头明确称它为 aikimi.exe（LiveMaker）中文支持。活动 IAT hooks 改 IsDBCSLeadByteEx 的 codepage 为 936、将 CreateFontIndirectA 的 charset 设为 GB2312 并选 simhei，还挂上 SetWindowTextW。patch_sjis 会把 EXE 固定地址 0x1C2D1C 处的 4 字节 codepage 值改为 936。patch_strings 则在两个固定地址先比对原字节，再替换为嵌入式汉字节串。

## 文件覆盖项实际状态

源码注释明说 GetModuleFileNameA 的原始 overlay 路径获取“不工作”，CreateFileA 的游戏行为“很奇怪”。CreateFileA_hook 虽然实现了重定向 00000001.lsb，却未在 install_iathooks 中安装。install_inlinehooks 对 IsDBCSLeadByteEx 地址配上 CreateFileA_hook 也不构成正确的 API wrapper 配对，因为二者参数和返回 ABI 不同。不能把这两段写成已证明生效的 loose-LSB 自动重定向。

SetWindowTextW hook 会把调用方传入指针当可写缓冲并复制固定文本。若传入只读常量字符串，这会写入只读内存。不要照搬该函数。此处需要验证目标调用和写入权限，或只构造独立的宽字符输出缓冲区。

## 对话文本路径

当前源码展示的是 DBCS lead 判断和固定 codepage patch，没有展示通用对话 decoder、line measurement 或 draw API 改成 W 接口。确认 LSB 文本最终如何进入 VM 及行布局，再试 CP932 双字节、CP936 双字节和 ASCII 控制码混排。记下脚本 loader、文本对象、测宽结果和最终画面，不能由名字或封包写入能力推导运行时效果。

## 版本边界

源码 v0.1.1 带固定地址，未给出在本项目可确认的原版 EXE SHA-256 和游戏截图。只将它视作一个针对特定 aikimi.exe 构建的补丁源码案例，不给所有 LiveMaker 游戏套同一地址。

