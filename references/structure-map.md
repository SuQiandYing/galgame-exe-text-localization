# 本地资料分布结构

## 这份 Skill 处理什么

主线是修正目标游戏 EXE/DLL 对译文字节的运行时处理，调查 decoder、字符步进、长度、测宽、字形和绘制。资源文档回答文本文件从哪里来、如何准备样本。两条工作线通过程序收到的文本字节相接。

## 目录职责

| 位置 | 职责 | 使用时机 |
|---|---|---|
| SKILL.md、references/scope-boundary.md | 说明目标与错误边界 | 开始任务时 |
| references/runtime-core/、references/runtime-*.md | 运行时调查、编码决策、调用追踪、补丁和回归 | 日常主线，按故障现象选择 |
| references/runtime-cases/ | 指定作品或构建的 EXE/DLL 补丁案例 | 已确认相似运行时错误后 |
| references/implementation-notes/、references/engine-routes/ | 特定实现、版本和模块的断点线索 | 目标运行时已有对应线索后 |
| references/input-layer/、references/resource-candidates/ | 文件读取、脚本格式、归档和样本准备 | 程序的实际输入字节仍不清楚时 |
| references/source-notes/、references/local-library/ | 本地来源摘录、网址及出处状态 | 需要核对特定技术结论或原出处时 |
| references/iteration/ | 成功实战记录和适配经验 | 完成目标游戏回归后 |
| scripts/、reports/ | 索引、来源维护、校验和覆盖报告 | 更新或验证本地资料时 |

## 默认阅读路径

1. 阅读 [EXE/DLL 文本运行时核心](runtime-core/README.md) 和 [任务边界](scope-boundary.md)。
2. 按照故障现象打开一篇编码、字符、测宽或字体文档。
3. 已观察到目标版本的具体引擎模块或调用后，再从运行时案例和实现笔记里选一篇匹配资料。
4. 输入文件或字节确实缺失时，才进入输入层；一次任务无需通读引擎路线、格式表或全部来源卡片。

## 网站内容失效时

网站来源卡片保留本地可读摘录、网址、抓取状态和校验信息。来源失效时可先从本地主题文档和卡片继续调查，来源刷新用于复核当前状态与发现更新。
