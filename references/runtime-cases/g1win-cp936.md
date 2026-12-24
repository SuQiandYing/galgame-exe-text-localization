# G1WIN 单游戏 CP936 补丁

## 固定案例

固定来源为 [YuriSizuku/GalgameReverse 的 amanomiko_patch.c](https://github.com/YuriSizuku/GalgameReverse/blob/f464b803ae344b7e09a429786977e0ff10a19be2/project/ffa/src/amanomiko_patch.c)。文件标题明确写作 G1WIN.EXE，《天巫女姫》中文支持，补丁 v0.1.1。历史备注说明目标为 newer-version LZSS 和 GBK 支持。不可把其中绝对地址转给另一个 EXE。

## 跟踪到的实现

CreateFontIndirectA hook 将 LOGFONTA charset 设为 GB2312_CHARSET，并把字体名写成 simhei。WideCharToMultiByte 和 MultiByteToWideChar hook 把传入 codepage 固定为 936。_ismbblead hook 以 Ch 大于 0x80 作简单判断，_setmbcp hook 将 CRT multibyte codepage 固定到 936。另有多个目标内函数 RVA hook，连接 LZSS 处理、注册表、窗口过程及 DrawText 路径。源码声明 DrawText_Hook 的原生 ABI 与地址，并把它加入内部 hook 表。

同提交的 amanomiko_patch.cpp 给出这条 DrawText 路径的实现。它逐次调用 GetTextExtentPoint32A 与 TextOutA，对首字节大于 0x80 的项目按两个窄字节处理，累积像素宽度，再以 FontManager.GetGBKFont 选择 font。特例字节值 0xECA1 以 GetTextExtentPoint32W/TextOutW 画 musical note。DrawTextSingle 取得文本缓冲区后调用这个自定义绘制路径并将结果交给 UpdateLayer。它是代码中真正重新实现布局测量和绘制的部分，不只是改 GDI charset。

这比单纯改 system locale 更直接，但它是固定程序内地址的游戏专用方案。源码能证明 hook source 存在，不能单凭它证明所有路径对 CP936 完整正确。简化的 lead-byte 判断没有检验合法 trail byte 区间，不能当作规范 GBK scanner。DrawTextA 的实际代码页仍须按目标进程实测。如果窗口 HDC 的 ANSI codepage 不是 936，换成 GBK 字体不等于 TextOutA 会把 GBK 字节按 936 解码。DrawTextSingle 还在空指针判断之前先解引用 pszText。复现调用时需确认目标 caller 是否保证非空。

## 复现实验

保留原始 CP932 场景作为对照。核验 CP932/936 输入经过转换 API 时每次的输入长度与输出单元数，再观察内部 DrawText hook 收到的是字节数还是字符数。分别测试 trail byte 范围、连续 ASCII、混排、结尾命令码和不能映射字。字体检查包括最终选中 face、字形存在性、度量结果及像素输出。

## 未验证项

当前项目没有 G1WIN 游戏 EXE、补丁构建产物或独立运行记录。引用的 RVA、内部 DrawText 地址和序言匹配项只适用于原补丁对应版本。该源码样本不建立新的 GARbro Brand/Engine 标签映射。

