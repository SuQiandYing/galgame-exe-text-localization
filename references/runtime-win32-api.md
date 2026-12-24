# Windows 字符边界与测量 API 调查笔记

这页服务于 EXE/DLL 运行时调查。它把常见 Windows API 放在 decoder、字符步进、测宽和绘制链中，帮助判断一个旧引擎是否仍然按 CP932 双字节逻辑处理译文。API 名称本身不能证明目标程序实际调用了它，最终结论要绑定导入表、调用栈、参数和目标文件 SHA-256。

## API 在调用链中的位置

| API 或接口 | 观察重点 | 常见误判 |
|---|---|---|
| `CharNextA` | 从窄字符指针推进到下一个字符，确认它使用的系统字符集和终止条件 | 把一次指针推进当作所有 UTF-8、GBK 和 CP932 字符都适用 |
| `IsDBCSLeadByteEx` | 按指定代码页判断一个字节是否为 DBCS lead byte | 用它判断 UTF-8 起始字节，或把判断结果直接当作 Unicode 字符数 |
| `GetStringTypeA/W` | 字符分类发生在窄字节还是宽字符表示上，分类结果是否参与换行、光标和测宽 | 只改 decoder，保留旧的分类表和步进分支 |
| `TextOutA/W`、`ExtTextOutA/W` | 最终绘制使用的表示和长度参数，是否与测宽输入一致 | 只看到 `W` 入口就认为前面的内部字符串已经正确 |
| `GetTextExtentPoint32A/W` | 测宽调用的缓冲区、字符计数和选中的字体 | 让测宽按字节计数，绘制按 UTF-16 码元或另一份缓冲区计数 |
| DirectWrite `IDWriteTextLayout` | layout 创建时的 UTF-16 缓冲区、长度、字体集合和 fallback | 把 DirectWrite 的 Unicode 接口当成资源编码和脚本解析器 |

## 静态和动态检查

1. 在 PE 导入表、延迟导入和运行时模块中搜索 A/W 版本。记录实际调用模块，不能只看主 EXE。
2. 在原文显示前给窄字节缓冲区下断点，记录指针、可读范围、终止字节、调用者和返回值。
3. 对同一个字符串分别记录输入字节数、字符步进次数、内部 UTF-16 码元数、测宽参数和绘制参数。
4. 用 ASCII、日文假名、CP932 双字节字符、简体中文、UTF-8 三字节字符和包含控制码的长句逐项触发。
5. 如果 `CharNextA`、`IsDBCSLeadByteEx` 或自定义 lead-byte 表参与循环，继续追踪所有使用该结果的换行、裁剪、光标、历史和自动播放路径。
6. 如果运行时已经进入 `TextOutW`、`GetTextExtentPoint32W` 或 DirectWrite，检查上游转换是否严格失败，以及字体 fallback 和 glyph cache 是否覆盖译文字形。

## 修改边界

- `CharNextA` 和 DBCS 分类只说明窄字节边界。把文本改成 UTF-8 后，需要同步调整终止、字符数量、控制码扫描、换行和所有缓存键。
- `TextOutW` 或 DirectWrite 能接收 Unicode，不会自动修正脚本解析、字符串表长度和资源写回格式。
- `GetTextExtentPoint32A/W` 返回测量结果时，调用者仍可能使用旧的固定字宽或自定义宽度表。需要把测宽结果跟到实际换行和裁剪分支。
- 私有 glyph atlas 可能绕过 GDI 和 DirectWrite。此时要继续追踪字符到 glyph 的映射、atlas 坐标、advance 和缺字 fallback。

## 官方 API 资料

- [`CharNextA`](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-charnexta)
- [`IsDBCSLeadByteEx`](https://learn.microsoft.com/en-us/windows/win32/api/winnls/nf-winnls-isdbcsleadbyteex)
- [`GetStringTypeA`](https://learn.microsoft.com/en-us/windows/win32/api/winnls/nf-winnls-getstringtypea)
- [`GetStringTypeExW`](https://learn.microsoft.com/en-us/windows/win32/api/stringapiset/nf-stringapiset-getstringtypeexw)
- [`TextOutA`](https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-textouta) 与 [`TextOutW`](https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-textoutw)
- [`GetTextExtentPoint32A`](https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-gettextextentpoint32a) 与 [`GetTextExtentPoint32W`](https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-gettextextentpoint32w)
- [`IDWriteFactory::CreateTextLayout`](https://learn.microsoft.com/en-us/windows/win32/api/dwrite/nf-dwrite-idwritefactory-createtextlayout)
