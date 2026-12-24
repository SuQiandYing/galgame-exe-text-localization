---
name: galgame-exe-text-localization
description: 定位并修正 Windows Galgame EXE/DLL 的文本运行时问题。适用于代码页或 decoder 错误、中文乱码与截断、字符计数、测宽、字形和绘制异常。遇到输入文件字节来源不明时，才补查资源读取路径。
---

# Galgame EXE/DLL 文本运行时兼容

这个 Skill 处理游戏程序怎样解释并显示译文字节。实际修改点可能是 EXE/DLL 中的代码页参数、decoder、字符步进、长度计算、测宽或绘制调用。EXE 文件没有一个能统一切换所有文本的编码选项，补丁必须落在目标版本中已经确认的运行时代码。

文本从翻译结果和资源文件进入程序，再经过 decoder、字符处理、测宽、字体和绘制。资源抽取回答文本或字节来自哪里，运行时调查回答程序如何处理这些字节。先定位显示故障出现的第一处边界，缺少输入证据时再接入资源调查。

## 默认处理流程

以本次加载的 `SKILL.md` 所在目录为正式技能根目录。始终通过该目录下 `scripts/record_runtime_experience.py` 的绝对路径执行经验命令。独立测试目录用于游戏、报告与证据，禁止复制技能到测试目录执行迭代。

1. 固定游戏版本、启动链、实际加载的 EXE/DLL、架构和 SHA-256，保存可重复触发的故障现象。用 `review` 查询相同文件与角色的历史经验，复核当前版本的调用路径。
2. 核对同一条译文的源字节和目标程序收到的字节，记录预期编码。这样可以先区分输入文本或文件的问题与程序处理问题。
3. 从实际测宽或绘制调用向上追踪目标 EXE/DLL 的字符串、字符步进和 decoder，找到第一个错误边界。
4. 记录输入字节数、内部表示、字符计数、控制码、测量宽度和绘制计数，在已证实的最早错误处实施补丁。
5. 回归不同文本界面、混排、长文本、控制码、换页和缺字情况，保存目标文件差分及可复验结果。
6. 真实游戏回归通过后，必须在交付前主动完成[经验迭代和推送](references/iteration/README.md)。依次执行 `prepare`、补全报告、`validate`、`apply`，由脚本回查指纹、提交经验并推送至 `origin/main`。已有验证报告时直接用原报告继续。失败、阻断和部分通过的结果写入本地观察库。

## 迭代完成条件

- 发布前逐项检查技能正文、案例、摘要、来源和备注。用“主程序”“首章脚本”“译文输入”“测宽轨迹”等角色描述文件，保留编码、调用位置、长度、条件和回归结论。个人目录、绝对或相对路径、真实文件名、账户、设备名、会话标识和原始日志只留在仓库外的本地证据中。
- 本地报告仅在目标、证据和验证项的路径字段填写真实位置。公开记录自动换成编号。隐私检查报错时，根据字段名将内容改写成技术描述，重新运行 `validate` 和 `apply`。补推受阻时逐个检查待推提交，后续删除文件仍会留下旧提交。
- 核对 `apply` 返回的 `record_id`、`match=exact` 和 `sync.commit`。只有退出码为 0 且 `sync.status` 为 `pushed` 或 `up-to-date`，才能报告迭代完成。交付时列出记录 ID、同步状态和远端提交号。
- 遇到旧版 `local-only`、临时副本、缺少 Git 配置或仓库地址不符时，回到正式技能仓库，用同一报告重新执行 `apply`。禁止通过移除 `.git`、取消绑定或切换到临时副本绕过同步。
- `pending` 表示提交仍待核验。主动处理可恢复原因，执行 `sync` 补推，再用原报告重跑 `apply` 确认。确实受阻时，明确报告未完成的步骤、原因及可恢复的报告路径或提交号。

## 按需打开资料

- 初次使用时读[任务边界](references/scope-boundary.md)和[运行时核心](references/runtime-core/README.md)。
- 乱码、问号或截断时读[编码改动决策](references/exe-encoding-change.md)。
- 调用追踪或 Windows API 分析时读[运行时调查流程](references/ai-investigation-workflow.md)、[调用追踪](references/runtime-branch-tracing.md)或[字符与测量 API](references/runtime-win32-api.md)中当前需要的一页。
- 目标调用指向特定引擎后，若 `review` 没有命中当前构建，先查[同引擎实战适配页](references/iteration/adapters/README.md)。从旧记录提取可复核的解码、长度和绘制条件，在当前版本重新定位。仍缺证据时选读匹配的[运行时案例](references/runtime-cases/README.md)或[实现笔记](references/implementation-notes/README.md)。
- 只有程序实际读取的文件、原始字节、解密结果或记录边界仍有缺口时，才读[输入来源附录](references/input-layer/README.md)。

**无需通读全部引擎、解包和来源卡片。** 每次围绕目标构建与当前错误边界选择资料。
