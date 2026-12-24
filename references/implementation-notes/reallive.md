# RealLive 与 rlvm

## 证据范围

eglaysher/rlvm 固定提交 e38cda7783dc67539ce27901596ed93a2bb5c826。rlvm 是 RealLive 虚拟机克隆。代码描述它的 CP932、CP936 和 CP932 字节空间转换选项，不是所有 Key 系游戏原版程序的构建状态。

## 重要技术区分

rlvm 的 string_utilities.h 将原始 CP932 与 transformation 1 的 CP936 区分，并注明后者是一种映射进 CP932 代码空间的汉化方案。转换到 Unicode 的入口在 string_utilities.cc，Shift-JIS 字符步进 helper 也在该文件。这是一种特定 RealLive 汉化数据路线，不等于把 GBK 字节任意塞进旧字符串。

## 修改与验证步骤

1. 先证实待处理游戏确实运行 RealLive 格式，确认目标引擎 fork 和汉化包使用哪一种变换。相同品牌在不同发售年份可能更换引擎。
2. 若采用 transformation 1，确认输入字节对应转换表的确切方案，并只在相应 CP932-to-Unicode 路径还原。错误的 transformation 可产生看似合法但完全错误的汉字。
3. 继续检视所有以 CP932 步进的 name parser、control token、line wrap、choice、历史与保存路径。把替换后的 Unicode 码点送到宽度和绘制路径。
4. 用中日文混合、CP932 保留原文、GBK 特有字符、ASCII 控制符和不可表示字符模拟转换错误。验证真实 interpreter 中空格、Ruby、全角标点和词间断行。
5. 原版 EXE 地址和调用约定按游戏版本单独证实。rlvm 成功解码并不表示商业原版采用相同函数或转换表。

函数声明、转换种类和 Shift-JIS 字节步进见 [string_utilities.h](https://github.com/eglaysher/rlvm/blob/e38cda7783dc67539ce27901596ed93a2bb5c826/src/utilities/string_utilities.h#L35-L86)，实现见 [string_utilities.cc](https://github.com/eglaysher/rlvm/blob/e38cda7783dc67539ce27901596ed93a2bb5c826/src/utilities/string_utilities.cc#L39-L71)，转换设置枚举见 [rlmachine.h](https://github.com/eglaysher/rlvm/blob/e38cda7783dc67539ce27901596ed93a2bb5c826/src/machine/rlmachine.h#L218-L232)。
