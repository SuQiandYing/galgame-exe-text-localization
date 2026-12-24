# ADVPlayer 游戏补丁的 `^8` UTF-8 字符串通道

## 固定来源

固定来源为 [regomne/chinesize 的 AdvPlayer/hook_proj2](https://github.com/regomne/chinesize/tree/0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f/AdvPlayer/hook_proj2)。`main.cpp` 的活动 hook 表选用版本 1.9 的脚本读取 call-site RVA `0xF0D40` 与选串 RVA `0xF093F`。1.5/1.7 路径在源码里注释。没有本项目对目标商品 EXE 的独立哈希/实跑记录。

## 运行时替换顺序

`MyReadInst_v19` 先确认预期返回地址，再根据 VM 当前 script start/end 和 offset 调 `replace_string`。后者对当前脚本开头最多 0x1000 字节算 CRC，按脚本 CRC 选 `TextInfo`，再按当前 byte offset 二分查找台词行。命中时返回带 `^8` 前缀的译文，并按原串是否为姓名行或带 wait 结束标记来保留对应控制内容。未命中则原样调用旧函数。

活动的 `points2` 还 hook `kernel32!MultiByteToWideChar` 到 `MyMbToWc2`。只有原 codepage 为 932 且有 `^8` 前缀的字符串会把 codepage 改为 `CP_UTF8`，flags 设为 0，输入指针跳过两字节标记，显式长度减 2。未带标记的路径仍按 932 交给原 API。这个设计不是把整个进程 ACP 改为 UTF-8，也不是把所有 CP932 文本改成 GBK。

## 验证重点

- 目标版本的 script CRC、首 0x1000 字节边界、offset 单位和 v1.9 栈/寄存器约定要与源码一致。源码注释显示换版本时还需适配局部变量偏移。
- 单测需覆盖带 `^8`/不带 `^8`、NUL 终止和显式长度、marker 后截断序列、姓名/等待控制符、原文回退、长译文及翻页/历史重绘。
- 项目源码没有把该路径验证为 UTF-8 to GDI W 绘制。需继续追踪宽度、换行、字形 lookup 和 renderer，不能以 decoder hook 命中作为排版完成。

