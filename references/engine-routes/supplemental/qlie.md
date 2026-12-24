# QLIE

## 先确认作品与资源路线

固定游戏版本、主 EXE/DLL、pack 文件哈希和实际加载路径。现有工具材料分别覆盖固定作品的 version.dll/TStream 封包观察与特定 pack/DPNG 图像。两条路线的作品范围不同，不能合并为所有 QLIE 游戏通用格式。

## 从资源读取返回点到文本显示

跟踪目标进程实际打开的 pack、读取键和返回缓冲区。若运行时有 TStream 或代理 DLL，记录模块、调用顺序、归档虚拟路径、缓冲区 owner 和返回长度。随后将解密或解压后的文本候选接回脚本 parser、内部字符串、decoder、字符分类、测宽和绘制。

字体、DPNG、对白字符串和窗口文案分别归类。只有实际命中转换或绘制路径后，才报告代码页行为。读取器支持、字体 hook 和归档重定向各自只证明对应层。

## 回归范围

测试对白、姓名、选项、历史、控制码、长译文、图片文字、字体缺字、存档和资源优先级。报告应列出对应作品构建与被修改模块哈希。

## 来源

- [QLIE 调查路线](../../implementation-notes/legacy-engine-routing.md)
- [QLIE 字体与代码页案例](../../runtime-cases/qlie-font-and-codepage.md)
- [RxQLIE 固定提交](https://github.com/ZQF-ReVN/RxQLIE/tree/df8e2bde6ce18504757c4c145103937d852ec6ac)

