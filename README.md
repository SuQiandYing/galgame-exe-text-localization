# Galgame EXE/DLL 文本运行时兼容

这份 Skill 的主任务是定位并修正游戏 EXE/DLL 如何处理译文字节。代码页或 decoder 决定程序怎样读入字符，字符迭代和长度关系到文本是否截断，测宽、字体与绘制关系到字形和排版。

资源文件与 EXE/DLL 处理属于不同环节。资源调查确认文本从哪里来、程序收到什么字节。运行时调查确认这些字节在程序里如何被解码和显示。想解决中文显示问题，应先确认文本字节，再查目标程序中第一个处理错误的位置。

## 从症状选方向

| 观察到的现象 | 先处理 |
|---|---|
| 旧引擎需读取 UTF-8 剧本或可编辑的外置译文 | [原生模式、解释器改造、FVP 短引用与 QLIE 字码映射](references/utf8-workflow.md) |
| Artemis 正文正常，标签或回看错误 | [标签表和首个文本层的初始化顺序](references/engine-routes/supplemental/artemis.md) |
| GBK 或 UTF-8 版字体少、字体名变图标或选中无效 | [运行 Win32 枚举对照](examples/README.md#字体枚举对照)，[核对游戏实际字体和回退](references/binary-and-font.md) |
| QLIE 的旧档、字体、标题或退出框异常 | [逐项核验字典、缓存、VCL 窗体、动态赋值与按钮动作](references/engine-routes/supplemental/qlie.md) |
| 文件缺少预期译文，或程序没有读取译文文件 | 输入资源或程序读取路径 |
| 进程收到正确字节，转换结果乱码或变问号 | EXE/DLL 的代码页、decoder 和转换调用 |
| 字符正确，长句截断或控制码后错乱 | 字符步进、长度和字符串边界 |
| 文本正确，换行、点击位置或裁剪异常 | 测宽、布局和绘制参数 |
| 字符空白、方框或字形错位 | 字体 fallback、glyph 映射和绘制路径 |

## 默认工作流程

1. 固定游戏版本、实际运行的 EXE/DLL、架构、SHA-256 和可重复故障。
2. 对照同一条译文在文件和进程缓冲区中的字节。
3. 从实际测宽或绘制调用追踪到字符串、字符计数和 decoder。
4. 在首个已证实的错误边界修改，并检查共享调用者与下游计数。
5. 用真实游戏回归不同文本、界面、混排和长文本。
6. 保存调用轨迹、补丁差分和回归证据。真实游戏回归通过后，由 Skill 写入经验库并更新引擎适配页。

## 自动推送经验到 GitHub

真实游戏回归通过后，Skill 必须从正式仓库执行 `apply`。脚本校验报告，按目标指纹回查记录，自动提交经验 JSON、作品记录和引擎适配页，推送到 `origin/main` 并核对远端提交号。

游戏文件、截图、日志和含路径的报告保存在仓库外。公开经验按编号、作用和 SHA-256 引用目标及证据，正文描述技术条件。提交和补推时检查个人标识、文件名、路径及生成页面。

`apply` 和 `sync` 需要正式 Git 仓库、本地绑定的 `skill.experienceRemote` 和匹配的 `origin`。断网时保留提交，恢复后用 `sync` 补推。完成条件和恢复步骤见[经验自动迭代](references/iteration/README.md)。

## 按需查阅

- [任务边界](references/scope-boundary.md)和[运行时核心](references/runtime-core/README.md)说明如何分辨调查层并进入主线。
- [EXE 编码改动决策](references/exe-encoding-change.md)、[运行时调用追踪](references/runtime-branch-tracing.md)和[字符与测量 API](references/runtime-win32-api.md)用于定位运行时边界。
- [运行时案例](references/runtime-cases/README.md)、[实现笔记](references/implementation-notes/README.md)和[引擎路线](references/engine-routes/README.md)在目标程序已经出现对应模块或调用后再选读。
- [输入来源调查](references/input-layer/README.md)只在程序实际读取的文件或字节仍有缺口时使用。
- [本地来源卡片](references/source-notes/README.md)用于离线核对技术资料。

一次任务按当前故障选少量页面即可。完整目录见[结构地图](references/structure-map.md)。
