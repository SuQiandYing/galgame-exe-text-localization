# BGI 单游戏运行时补丁案例

## 已看到的补丁代码

固定来源为 [regomne/chinesize 的 BGI hook_proj](https://github.com/regomne/chinesize/tree/0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f/BGI/hook_proj)。入口在 main.cpp，资源读取接合点在 bgi.cpp。补丁把目标锁到特定 EXE 内的 RVA。源码注释出现《想いを捧げる乙女のメロディー》和“你喜欢的是哪个我呢？”窗口标题替换。这不是 BGI 全代际补丁。

活动中的 CreateFontW hook 把请求字体设成 SimHei，并把 charset 0x80 改为 0x86。活动中的偏移 hook 0x9edb7 在指定 WideCharToMultiByte 调用点把 ESI 改为 CP_UTF8。源码注释说明该点处理人名显示前又被转回 Shift-JIS 的情况。另一个 0x6f4fd 接合点调用 on_load_rsc，从 pic\<CP932 名称>.png 读取图片并覆盖游戏缓冲区。这是图像资源覆盖，不能算文字字节解码器。

## 编码和绘制边界

这条补丁证明存在一个调用点的 codepage 参数干预和字体 API 改写。它没有挂钩整个进程的 MultiByteToWideChar，源码中用于全局替换该 API 的函数处于注释状态。补丁选择在已定位的转换回转点修改一个寄存器，避免对其他路径做粗暴全局改码。

复现时按自己的 PE 重新定位 call-site，核验寄存器与调用约定。继续追踪该调用返回值、字符计数、姓名框宽度和最终绘字 API。字体名称替换能改变字体选择，却不能单独证明字形度量、折行和历史回放正确。

## 验证边界

当前项目没有这个商业 EXE 的基线哈希、构建产物或游戏内回归记录。不能据此声称 BGI 普遍支持 UTF-8，也不能把 PNG overlay 描述成脚本文本回写能力。

