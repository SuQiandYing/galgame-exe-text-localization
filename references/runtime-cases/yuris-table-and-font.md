# YU-RIS 内嵌 SJIS 表与字体 hook

## 源码定位

固定来源为 [YuriSizuku/GalgameReverse 的 yuris_patch.c](https://github.com/YuriSizuku/GalgameReverse/blob/f464b803ae344b7e09a429786977e0ff10a19be2/project/yuris/src/yuris_patch.c)，v0.2.1。CreateFontIndirectA hook 把字体指定为 simhei 并把 charset 设为 GB2312。安装过程另搜索一个和 sjis ASCII table 相匹配的长内存模式，再以 gbkAsciTable 字节数组替换该表。

此源码没有把 MultiByteToWideChar/WideCharToMultiByte 改为 936，也没有证明游戏的所有字符串按 GBK 解码。表的名称和注释支持“修补程序内嵌字符分类数据”这一有限结论，但表有多个潜在消费者。必须在目标二进制确认交叉引用和索引方式，才能说它改了字符步进、合法性判断还是特定渲染行为。

## 重现目标

先核对运行时找到的内存签名唯一性和表大小。留存命中前后字节，运行一次 ASCII、日文 CP932、译文 GBK、非法双字节和跨行断点样本，追踪读表 call-site。再检查字号与字体选择、每字符测宽和最终绘制是否共享表的判断逻辑。表补丁与 GDI font hook 分开验证。

## 限制

v0.2.1 来源没有本项目可独立重跑的商业目标 EXE 和截图。不要将 256 字节替换表从一种 YU-RIS build 直接搬到另一种，也不能把关联 YU-RIS 引擎的 GARbro 条目自动归为相同私有版本。

