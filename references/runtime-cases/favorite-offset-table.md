# Favorite 脚本偏移表运行时替换案例

## 被修改的程序路径

固定来源为 [regomne/chinesize 的 FAVORITE/fav_hook2](https://github.com/regomne/chinesize/tree/0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f/FAVORITE/fav_hook2)。入口 main.cpp 在进程附加时加载外置字符串与索引表，在四个固定 call-site hook 中替换脚本解释器准备传出的 char 指针。fav.cpp 用当前字符串地址减去脚本基址得到偏移，再在索引表 binary search。命中后把调用栈上的字符串指针换成翻译表字符串。这是运行时指令字符串引用替换，不是把归档里的文本直接改掉。

外置文本从 txt\%04d.txt 读取。LoadATxt 识别 UTF-16LE BOM，使用 WideCharToMultiByte(936, ...) 生成 CP936 字节，再由 SplitTxt 按 LF 拆记录。CreateFontA 与 EnumFontFamiliesExA hook 只改 lfCharSet 为 0x86。可见代码没有把 GDI 文本 API 改成 W 版本，也没有展示通用自动换行改造。

## 数据约定

索引文件按 DWORD 读取，按四字节项目查找。ScriptObject 是 pack(1) 下的显式字段布局，hook 还从 ESI、EBX 和栈寄存器取地址。位数、游戏构建、VM 布局变化、RVA 与脚本重编译都可能使假设失效。必须确认字符串对象是否借用指针，以及 VM 指令按长度字段、NUL 还是原始脚本边界取字节。CP936 文本可转换并不证明内部容量或行宽足够。

## 目标版验收

记录 EXE 哈希并核验四个 hook 的原指令和调用约定。用原始偏移、翻译偏移、索引缺失和文本行尾追踪指针。确认 UTF-16LE 到 CP936 的返回长度、NUL 终止和索引计数一致。分别验证对话、选项、历史及保存后重开。没有相同目标 EXE 时，不复用源码中的硬编码地址。

