# QLIE 字体 hook 与未接入的 UTF-8 码页路径

## 固定来源

来源为 [regomne/chinesize 的 QLIE/hook_proj/main.cpp](https://github.com/regomne/chinesize/blob/0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f/qlie/hook_proj/main.cpp)，固定提交 `0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f`。这是仓库内的社区 hook 项目源码，不代表所有 QLIE 版本，也没有在本项目独立运行目标 EXE。

## 活动代码与未接线代码

- `DllMain` attach 会调用 `PatchMemory`，然后安装 `points2`。该活动表将 `CreateFontIndirectA` 与 `EnumFontFamiliesExW` hook 到字体函数，并把 `lfCharSet` 改为 `0x86`。这属于字体选择路径。
- `MyMBCS` 试图在 `CodePage == 0` 时识别 UTF-8 BOM，跳过 BOM 后调用原 `MultiByteToWideChar`。源码写的是 `CodePage == CP_UTF8;` 比较表达式而不是赋值，因此即使接入也不会把 `CodePage` 改成 `CP_UTF8`。此外 `points2` 中对应 `MultiByteToWideChar` 的 hook 行被注释。
- `MyMBCS` 在原 API 调用 `return` 之后还有日志/字符串处理代码，按当前控制流不可达。不能把它描述成活动翻译、decoder 或 Unicode 后处理。
- `WideCharToMultiByte` hook 也处于注释状态。当前源码能够证明活动字体 charset hook 与 patch memory 调用，不能证明 UTF-8/BOM 转换链工作。

## 目标版本核验

若遇到 QLIE 作品，先确认主脚本 loader 和 CRT 版本，动态观察 `_setmbcp`、`MultiByteToWideChar` 和内部脚本 decoder 是否实际命中。再检查窄/宽字符串的长度字段、测宽路径、字体回退和 draw caller。此社区源码最有价值的部分之一是它显示了未接线与控制流不可达的伪改码路径，不能作为可复制的 QLIE UTF-8 方案。

