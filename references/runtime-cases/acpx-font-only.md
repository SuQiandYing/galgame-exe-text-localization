# ACPX 字体 charset 案例

## 代码实际做什么

固定来源为 [regomne/chinesize 的 ACPX hook_proj2/main.cpp](https://github.com/regomne/chinesize/blob/0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f/ACPX/hook_proj2/main.cpp) 与 [acpx.cpp](https://github.com/regomne/chinesize/blob/0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f/ACPX/hook_proj2/acpx.cpp)。它对 CreateFontIndirectA 的 LOGFONTA.lfCharSet 设为 0x86，另有针对特定程序版本的文件调用和大小写比较 hook。CreateWindowExW 的标题改写函数存在，但 main.cpp 中的接入行处于注释状态。

acpx.h 定义 TextOutA 包装接口。acpx.cpp 里逐字转 TextOutW 的实现和 main.cpp 中 TextOutA hook 注册都处于注释状态。这个片段只能支持字体 charset 改写，不能支持“已把 TextOutA 全面切换为 Unicode 渲染”或“已改好 GBK 自动换行”。

## 诊断用途

这是一个重要的反例。CreateFontIndirectA 的 charset 和字体枚举选择可能让中文字体可被 GDI 选择，但窄字符的解释由 ANSI 路径和系统代码页决定。未注册的 TextOut hook 不会变成运行时能力。分析新游戏时，要分别确认 decoder、测宽和 draw API 是否处于活动代码路径。

仓库没有绑定到该 ACPX 代码的目标 EXE 哈希和运行结果。GARbro 标签也没有因文件夹名就自动关联。

