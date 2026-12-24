# AliceSoft 与 XSystem4

## 证据范围

XSystem4 是解释 AliceSoft System 4 游戏格式的开源实现，固定提交 d3aa29d01e740d00c160dfb9a14b445cd6a8167c。它运行游戏数据，不代表某款官方 game.exe 被改成 GBK。兼容矩阵中的 Unknown、Unsupported 和不同版本状态不可合并成一个全局结论。

## 公开实现中的 GBK 路线

XSystem4 的 game_compatibility.md 为标记为 GBK 的中国版本说明目录级配置文件 .xsys4rc，示例设置 encoding = gbk 并选择 SimSun 或 Microsoft YaHei 字体。此路线是该 interpreter 的配置与运行时能力，不能保证原版程序会读取此配置文件。

## 对 XSystem4 interpreter 的维护步骤

1. 用 game compatibility list 精确检查目标 title 和支持状态，再读其资源版本和 interpreter requirements。
2. 确认 GBK 情景脚本、界面字符串和资源名分别走哪种 decoder。禁止将配置字段支持范围扩大到该项目未声明的游戏版本。
3. 改动文字解析后检查 token、字符步进、换行和字体 fallback。测试简中不可表示字符与混合日文，并检查 subtitle／backlog 与存档。
4. 若研究商业原版，单独定位 game.exe、相关 DLL 和真实调用链。XSystem4 的 configuration file 不能当作原版 EXE 选项。

GBK 说明和配置例子见 [game_compatibility.md](https://github.com/nunuhara/xsystem4/blob/d3aa29d01e740d00c160dfb9a14b445cd6a8167c/game_compatibility.md#L102-L109)。
