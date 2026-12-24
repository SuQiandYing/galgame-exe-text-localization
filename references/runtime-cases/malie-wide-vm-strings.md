# Malie VM 宽字符串台词替换

## 固定来源与目标层

来源为 [regomne/chinesize 的 Malie/hook](https://github.com/regomne/chinesize/tree/0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f/Malie/hook)，固定提交 `0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f`。这是游戏专用注入项目，注释和窗口标题涉及《相州战神馆学园 八命阵》。它改的是 VM 已形成的 UTF-16/`wchar_t` 字符串对象，不是把 EXE 的 CP932 decoder 改成 GBK。

## 台词索引与脚本 token

`malie_init` 读取 `txt/start` 并用重复 8 字节 key `8ugjiyhz` XOR 出 key material，解开 `txt/00` 到 `txt/19` 的 UTF-16 行表。行表中 `#<index>` 标出一段翻译索引。`txt/str.idx` 保存偏移，`txt/99` 保存同样 XOR 处理的 UTF-16 字符串，形成 `offset -> translated string` 表。

`MalieString::init` 扫描宽字符 VM buffer，把控制字节 0-7、换行、ruby、voice 和变量片段识别为非普通台词区域，保存可替换区间。导出/导入约定用 `&{`、`|`、`}` 表示内部 ruby/newline/NUL token，并对 `v_` 开头的变量字段保留原始片段。

## 已安装的程序入口

`main.cpp` 在固定主模块偏移 `0x1bbcec`、`0x1bb06f`、`0x1b4500`、`0x1b06f0`、`0x1b569c` 安装字符串表、VM data、data-string 和库路径 hook。`MyReadStrTbl` 以寄存器/栈上的当前索引和 `ESI` 宽字符串构建对象，再把替换结果复制到静态 `wchar_t[1024]` 并用 `ECX = new_str.length() * 2` 改写长度。后续 `MyReadDataString` 以 VM data 基址相对 offset 替换指针。

## 风险和实测要求

这些 RVA、寄存器、控制 token 和数据文件名均为该补丁目标假设。`static_str[1024]` 的 memcpy 前没有长度检查，译文超长有越界写入路径。`g_data_tbl`/`g_strs` 的初始化顺序和后台线程同步也需对照该版本。项目没有展示由这些宽字符串入口到测宽/绘制 API 的完整调用链。实测应核对每个字符串路径的 UTF-16 单位、控制 token 复制、首部/末尾界限和渲染调用，并将资源替换结果与 EXE runtime 证据分开。

