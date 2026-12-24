# NScripter2 公开实现的运行时参照

## 资料范围

本页依据 NaokiTakahashi/NScripter2 固定提交 855f3576e0a75ee2e8a63a21883944f64611242d 的 Lua 层文件。它用于帮助解释已经在目标程序中观察到的 NScripter2 或相近运行时边界。这里的代码属于公开实现，不能直接证明商业 nscr2.exe 或其它 NScripter 版本使用相同调用链。

## 输入转换入口

root.lua 设置 basic.utf8_flag，然后从 00.txt 到 99.txt 中查找脚本。读取结果在标志为 0 时经过 encoding.ansi_to_utf8，再传给 basic.loadscript。这段公开代码把文件字节、输入编码和内部脚本入口分成了可观察的边界。

目标 EXE/DLL 调查时，先确认实际读取的文件、标志来源、转换函数的输入和返回值，再判断故障发生在文件输入、ANSI 转换还是脚本解释。看到脚本文件名本身不能替代这些观察。

## UTF-16 长度和字体绘制

system.lua 的 ZLEN 先调用 encoding.utf8_to_utf16，再返回转换结果长度。FONT_PUT_FORMAT 同样把显示文本转换为 UTF-16 数组，使用 ptr 逐项读取字符，并通过 FONT_PUT_CODE 调用字体对象的 put。font.create 创建文本和 Ruby 字体，opt.px、opt.py 保存横向和纵向步进。

这条路径还处理控制标记、Ruby、逐字等待、换页、换行、禁则和 backlog。basic.text 写入 backlog 后调用 basic.exec_call，调查对白、历史和重绘时要确认它们是否共享同一个字符串对象和绘制入口。

## 对 EXE/DLL 调查的帮助

| 已观察到的目标边界 | 可用的公开实现线索 | 仍需在目标构建确认 |
|---|---|---|
| ANSI 或 CP932 输入转 UTF-8 | basic.utf8_flag、encoding.ansi_to_utf8 | 实际代码页、转换参数和失败处理 |
| UTF-8 内部长度 | encoding.utf8_to_utf16、ZLEN | 长度是 UTF-16 单元、码点还是像素宽度 |
| 逐字符绘制 | ptr、FONT_PUT_CODE、font.put | 控制码、代理项、glyph、advance 和最终 renderer |
| 换行与 Ruby | opt.px、opt.py、禁则表和 Ruby 分支 | 目标版本的布局缓存、测宽和重绘路径 |

## 证据边界

这份笔记只记录固定提交中 Lua 层实际写出的行为。它可以提供断点候选和回归项目，不能单独生成商业 EXE 的补丁位置、编码结论或兼容承诺。成功经验只有在目标文件哈希、完整运行时轨迹和真实游戏回归完成后，才进入自动迭代记录。

## 来源

- [root.lua 固定提交](https://raw.githubusercontent.com/NaokiTakahashi/NScripter2/855f3576e0a75ee2e8a63a21883944f64611242d/%E3%82%A8%E3%83%B3%E3%82%B8%E3%83%B3%E6%9C%AC%E4%BD%93/root.lua)
- [system.lua 固定提交](https://raw.githubusercontent.com/NaokiTakahashi/NScripter2/855f3576e0a75ee2e8a63a21883944f64611242d/%E3%82%A8%E3%83%B3%E3%82%B8%E3%83%B3%E6%9C%AC%E4%BD%93/system.lua)

