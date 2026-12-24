# GalPatches/MAJOKOICHS/补丁详细信息.txt at 0f02aa7b66c931c923fee2e0b3423dfae34919f9 · Nomeluka/GalPatches · GitHub

## 资料卡片

- 原始网址：https://github.com/Nomeluka/GalPatches/blob/0f02aa7b66c931c923fee2e0b3423dfae34919f9/MAJOKOICHS/%E8%A1%A5%E4%B8%81%E8%AF%A6%E7%BB%86%E4%BF%A1%E6%81%AF.txt
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:21:31.244556+00:00
- 内容校验：ab1a2183e36b593f1ed0d3a665d5a949aac50357921c82e7c3163a1bf1ff7fbc

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/runtime-cases/softpal-pal-font-and-boundary.md](../runtime-cases/softpal-pal-font-and-boundary.md)

## 提取内容

Expand file tree
/
补丁详细信息.txt
Copy path
More file actions
Latest commit
History
94 lines (66 loc) · 2.66 KB
/
补丁详细信息.txt
Copy path
File metadata and controls
94 lines (66 loc) · 2.66 KB
Raw
Copy raw file
Download raw file
Open symbols panel
Edit and raw actions
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
77
78
79
80
81
82
83
84
85
86
87
88
89
90
91
92
93
94
PAL.dll中存在两种字符画图机制
1. 从内置DEFAULT_FONT.dat中提取字符位图并画图
2. 创建字体并调用GetGlyphOutlineA取得位图并画图
[机制一补丁方法]
1.将中文编码映射到日文编码
2.在PAL.0x10008010中，将从DEFAULT_FONT读出来的位图gm信息修改为对应汉字的GetGlyphOutline的信息（6个UINT）
3.在PAL.0x1001BED0中将buf中的位图信息改为对应汉字的位图信息。
[机制二补丁方法(这个简单，采用这个)]
1.在PalFontBegin中修改全局句柄中的字体编码值为0/1，使程序进入机制2
2.修改PAL.0x10008380中的字体结构体信息，charset=0x86
3.修改Pal.dll中的字体名称字符串。
[字符边界检查补丁]
1.在MAJOKOI.exe 0x4262B0处修改边界检查边界值
=======================================
//首先调用PalFontBegin做准备
PalFontBegin@0x10009150
获取全局设备句柄
.text:10009153 mov edx, dword_15117124
设备句柄偏移 0x1C8处记录了字体编号0/1/4
0&1代表两种可自定义的字体，使用机制2
4代表使用DEFAULT_FONT，使用引擎内置画图机制，机制1
.text:10009159 movzx ecx, word ptr [edx+1C8h]
如果是0&1，调用PAL.0x10008380，
PAL.0x10008380填写字体结构体信息，并调用CreateFontA创建字体
打印一句话创建一次字体
.text:100091AE call sub_10008380 @PalFontBegin
如果是4，不调用PAL.0x10008380
======================================
PalFontBegin返回后在主线程中做字符边界检查0x4262B0(IDAPRO MAJOKOI.exe)
再调用PalFontDrawText画图
PalFontDrawText@0x10009020
提取字符位图和画图功能由PAL.0x10008AD0实现
.text:10009070 call sub_10008AD0
======================================
PAL.0x10008AD0
如果为0&1，调用GetGlyphOutlineA得到位图
.text:10008B80 call esi ; GetGlyphOutlineA
如果为4，调用PAL.0x10008010从DEFAULT_FONT中提取位图并将位图放入新的buf中
并更新GLYPHMETRICS(gm)结构体
.text:10008C00 call sub_10008010
画图
======================================
PAL.0x10008010
从DEFAULT_FONT的buf中算出字符位图的偏移offset
EAX = charcode
offset1 =[EBX + (AH-0x80)*0xFF+AL]
offset = [EBX + offset1]
每个字符位图包含header和数据本体，header中有6个uint
uint a;//最小包络矩形宽
uint b;//最小包络矩形高度（实际字体高度）
uint c;//originX 字符左上角距原点水平距离
uint d;//originY 字符左上角距原点垂直距离
uint e = 0x1C;//到下一个字符水平距离
uint f;//数据本体字节数
f/b =实际字体矩形包络宽度a' >= a
比较一下PAL.0x1001BED0的二重循环a'&b'和a&b的关系
二重循环中的宽（内层循环）= f/b = a' >= a
高度（外重循环）= b - 1
调用PAL.0x1001BED0将位图信息放入新的buf中
=====================================
PAL.0x1001BED0
二重循环将位图信息放入新的buf，新的buf大小有0x1000字节可以使用
0x1001C02B: mov byte ptr ds:[eax], bl
从0x1001C03D前最后一个sub推断内重循环（宽）的控制变量在SS:[EBP-4]
从0x1001C052前最后一个sub推断外重循环（高）的控制变量在SS:[EBP-10]
=====================================

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

