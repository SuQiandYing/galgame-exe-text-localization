# 可运行的 Windows 编码与字形测试

## EXE 运行时差分实验

`scene_player.cpp` 是可编译的最小 Win32 对话运行时。它从自身 `.vntext` 记录读取明确 code page，对输入字节做严格转换，解析 `\n`/`\\` 显示控制符，使用 GDI W 接口测量和绘制中文，并以像素宽度换行。字体 glyph 查询也在绘制前验证。

`run_exe_lab.py` 先编译 CP932 基线 EXE，再在新文件中仅修改这个示例程序自有的四字节代码页字段，生成 CP936 与 UTF-8 两个实验版本。运行脚本时会检查哈希、实际屏幕缓冲区绘字像素、测宽与换行结果、日文负向对照、无效编码拒绝，以及基线文件未改变。它不识别或修补第三方商业 EXE，示例中的记录结构和偏移只属于刚编译出的测试程序。

要求 Windows、Python 3 和 Visual Studio C++ desktop tools。分别运行 x86 与 x64：

    python examples/run_exe_lab.py --arch x86
    python examples/run_exe_lab.py --arch x64

该实验展示了改动编码参数后必须一起成立的解码、脚本控制字符、字符表示、测宽、字形、绘制与换行路径。要用在真实游戏，仍须先从目标版本哈希和动态调用栈确认其实际 decoder、buffer、长度单位和 renderer，再编写专属补丁。

## Win32 API harness

win32_encoding_harness.py 是一个自包含的 Python 3 测试，使用 ctypes 直接调用 Windows MultiByteToWideChar、WideCharToMultiByte、GDI CreateFontW 和 GetTextExtentPoint32W。运行不需要 Visual Studio 或 C++ 编译器，也不读写游戏文件。

在项目根目录运行：

    python examples/win32_encoding_harness.py

成功结果包含以下检查：

- CP932 日文样本严格编码、解码和往返
- CP936/GBK 简体中文样本严格编码、解码和往返
- UTF-8 日中混排样本严格解码
- 中文不能表示为 CP932 时拒绝使用默认替代字符
- 非法 UTF-8 在 MB_ERR_INVALID_CHARS 下失败
- Microsoft YaHei 的 GDI UTF-16 测宽结果为正数

2026-12-21 在当前 Windows 主机上运行结果为 status: pass。样本的 CP932、CP936、UTF-8 字节长度分别为 8、8、18，GDI 测得三组文字宽度为 96、96、144 像素。终端输出采用 ASCII JSON 转义，避免终端代码页干扰结果阅读。

测试证明的是 Windows API 和当前字体环境的行为。它不证明某个商业游戏的私有解析器、字节步进、字体 atlas 或 EXE 版本可以直接使用这些 API。

## 字体枚举对照

在运行游戏的 Windows 账户下，从技能根目录执行。输出包含本机字体名，保存在本地证据目录。

    python -B examples/win32_encoding_harness.py --fonts

脚本创建与屏幕兼容的内存 DC，用空家族名分别查询三种字符集，按横排家族名去重。顶层的 `default`、`shiftjis`、`gb2312` 是各次枚举的数量。`families` 按通用枚举顺序列出每个家族的筛选命中情况和 TrueType 标志。按名称集合对照游戏列表，核实进程私有字体、渲染后端和引擎的二次过滤。

- `family` 是枚举名，`actual` 和 `charset` 取自用该名称创建并选入 DC 的字体。用这两项定位别名、系统替换和符号字体。
- `cp932_bytes`、`cp936_bytes` 按 Win32 严格往返计算，无法无损表示时为 `null`。`utf8_bytes` 和 `utf16_units` 分别记录字节数和码元数。四项均另加 1 才能存下终止零。
- `missing_label_units` 列出字体绘制自己名字时缺失的 UTF-16 单元。空列表也要看 `symbol`。符号字体可以为字母返回有效的图标字形。按[字体选择流程](../references/binary-and-font.md)在实际游戏复查名称、选中栏和正文。
