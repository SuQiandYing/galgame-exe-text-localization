# NeXAS 与 OpenNeXAS

## 证据范围

OpenNeXAS 是对 NeXAS 游戏格式与 VM 的开源重实现，固定提交 1bdbb98e4d1225d4bd492bd751f357cb83097ebe。它不是原厂 NeXAS 游戏 EXE 的源码，对不同版本的脚本语义和调用点需要按兼容矩阵逐一检查。

## 可观察的文本边界

include/text.h 声明游戏 CP932／Shift-JIS 到 UTF-8 的转换接口及 UTF-8/UTF-32 字符迭代。include/draw.h 描述前端绘制项目中的 UTF-8 string blob 与 byte length。实现用 CP932 解码后将字符串放入重实现的 VM。这里说明 UTF-8 byte length 与 Unicode 字符数不是同一单位。

## 重实现改码步骤

1. 让游戏资源解码器按实际资产选择严格的 CP932 或新加的显式 encoding。用错误信息区分非法输入与替代字符。
2. 转成内部字符表示后，让脚本 VM 语义保持兼容原始游戏的字符索引假设。若 VM 存的是 UTF-8 byte offset，所有用户索引须定义其单位并做边界核验。
3. 渲染 bridge 的文本长度按 UTF-8 bytes 传递时，后端必须在 UTF-8 codepoint 边界解码和测量。不要把 byte length 直接用于 glyph count。
4. 逐版本检查特殊汉化的可变长度编码、资源名和原版 DLL 行为。重实现为某个 title 添加 CP932 到 UTF-8 支持不等于原版 EXE 做了同样修改。

关键接口见 [text.h](https://github.com/kagaminehaku/OpenNeXAS/blob/1bdbb98e4d1225d4bd492bd751f357cb83097ebe/src/OpenNeXAS.Core/include/text.h#L7-L14) 与 [draw.h](https://github.com/kagaminehaku/OpenNeXAS/blob/1bdbb98e4d1225d4bd492bd751f357cb83097ebe/src/OpenNeXAS.Core/include/draw.h#L11-L53)，转换实现见 [formats/text.cpp](https://github.com/kagaminehaku/OpenNeXAS/blob/1bdbb98e4d1225d4bd492bd751f357cb83097ebe/src/OpenNeXAS.Core/src/formats/text.cpp#L1-L70)。
