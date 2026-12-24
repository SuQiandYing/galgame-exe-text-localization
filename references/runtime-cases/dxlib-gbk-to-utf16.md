# DxLib 游戏补丁中的 CP936 到 UTF-16 转换

## 固定来源与活动 call-site

来源为 [regomne/chinesize 的 DxLib/hook_proj/main.cpp](https://github.com/regomne/chinesize/blob/0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f/DxLib/hook_proj/main.cpp)，固定提交 `0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f`。代码中窗口标题指向《Girls Book Maker -The Beautiful Librettos-》。源码不是 DxLib 的通用补丁，也没有在本项目独立启动商业 EXE。

`DllMain` 的活动 inline hook 表把 `MyGetFontHandleCharCode` 安装在主模块 RVA `0x2f0dd0`，把 `MyConvString` 安装在 `0x3016e0`。前者将引擎返回的字体 handle codepage 932 改报为 936。后者只在源格式 `936`、目的格式 `0x04b0`（Windows code page 1200/UTF-16LE）时接管转换。

## 内部转换表和字节边界

进程启动时 `init_fnt_table` 将 65,536 个 16-bit 项从外置 `font.tbl` 读到 `SjisUnicodeTable`，或从编译期 `SjisFntTable`/`UnicodeFntTable` 初始化。`MyConvString` 用源字符串的 CP936 两字节数值索引该表并写 UTF-16；ASCII 和特定单字节范围走直接映射，末尾补 UTF-16 NUL 并返回字节数。

此实现有必须绑定版本验证的自定义字符分类。双字节分支只认 `0x81-0x9f` 和 `0xe0-0xfc`，`0xa0-0xdf` 被单字节处理，而 Windows-936/GBK 常规双字节范围会覆盖其中的一部分。它不能仅因函数参数标为 936 就被当作完整 GBK 解码器。双字节读取也未先证明 `i+1 < src_len`。输入尾字节、`0x5c`、表缺项、输出缓冲容量和 NUL 语义都要独立复测。

## 没有接通的其它函数

`MyGetCharcode` 中 932 到 936 的寄存器改写例程存在，但 `points` 表中三个 call-site 都是注释。`MyCFI` 字体替换函数定义存在，但活动 `points2` 只 hook `CreateWindowExW`，所以不能说它改了 GDI 字体。活动绘制/测宽 API hook 也没有出现。

目标版本验证应从两处活动 RVA 开始，追踪源/目的 format 标记、表项来源、长度单位和后续布局/绘制。没有对应 EXE 哈希时，禁止把这套表或固定 RVA 用到另一部 DxLib 游戏。

