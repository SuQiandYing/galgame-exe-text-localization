# SystemC hook 中 GBK 观察与活动字体路径

## 固定来源

来源为 [regomne/chinesize 的 SystemC/hook/src/lib.rs](https://github.com/regomne/chinesize/blob/0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f/SystemC/hook/src/lib.rs)，固定提交 `0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f`。该文件将 `encoding_rs::GBK` 用于读取 C string 后的调试输出转换，并引入 `SHIFT_JIS`。

## 活动范围

DLL attach 的活动 hook 只有 `CreateFontIndirectA` 和 `SetWindowTextW`。前者把 `LOGFONTA` charset 改为 `0x86` 并设置 SimHei。后者将指定窗口标题指针替换为常量 UTF-16 中文串。`CreateFileA`/`CreateFileW` 观察 hook 的构造项在活动向量里被注释，`on_create_file_a` 因而没有展示为已接入路径。

`from_c_str_ptr` 的 GBK decode 仅供 `on_create_file_a` 函数使用。不能因为源码 import 了 GBK decoder，就说游戏对话通过 GBK 解码。源码没有活动的对话 decoder、测宽 hook 或文本绘制 hook。

## 目标核验

该页面作为证据分类示例：区分“源码包含某个 decoder helper”和“活动 hook 调用该 helper”。真实游戏需动态验证对话字符串的原始编码、VM 字符串类型、measure 和 draw caller；窗口标题与字体 hook 只证明其各自界面路径。

