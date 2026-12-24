# 按需附录：资源候选目录

这里保存 GARbro 格式表的本地化索引。它的用途是帮助定位目标程序可能打开的归档、脚本和资源，给运行时调查准备可核对的输入样本。它的结论限于文件格式、读取器和输入准备。

阅读本目录前，先固定目标 EXE/DLL 和实际文本调用。资源索引适合在输入文件、资源键或缓冲区来源仍未确认时查阅。它不进入 EXE/DLL 编码调查的默认阅读路径。

## 目录结构

| 位置 | 内容 | 可以支持的判断 |
|---|---|---|
| [资源输入候选索引](../resource-candidates.md) | 472 条规范化格式记录和 236 个标签入口 | 根据标签、文件字段和签名查找候选资料 |
| [GARbro 读取器索引](../garbro-reader-map.json) | 固定源码目录与读取文件 | 解释归档或脚本结构 |

资源索引使用单一 Markdown 表和标签锚点，不为每个名称复制一份页面。具体作品的运行时结论放在 [运行时案例](../runtime-cases/README.md) 和 [实现笔记](../implementation-notes/README.md) 中。

GARbro 的 Brand/Engine 字段可能表示品牌、发行商、历史别名或格式标签。236 个标签来自原表拆分，不能换算为已经验证的 EXE 引擎数量。

## 运行时使用顺序

1. 先读 [运行时优先原则](../runtime-first-priority.md) 和 [AI 实战调查流程](../ai-investigation-workflow.md)。
2. 固定目标 EXE/DLL、架构和 SHA-256，找到游戏内可重复触发的原文。
3. 只有在实际读取文件、资源键或缓冲区未知时，才从本目录选择候选格式和标签线索。
4. 用目标程序的读取返回值核对资源候选，再回到 [运行时调用追踪](../runtime-branch-tracing.md)，继续跟踪 decoder、长度、测宽、字体和绘制。

格式读取器能说明归档或脚本结构。目标 EXE/DLL 的字符边界、内部字符串、长度单位、测宽函数和绘制 API 必须单独验证。

## 生成关系

索引由 `scripts/build_catalog.py` 从 `sources/garbro-source.json` 生成。修改数据源或模板后运行下面的命令。

```powershell
python -B scripts/build_catalog.py build
python -B scripts/verify_project.py
```
