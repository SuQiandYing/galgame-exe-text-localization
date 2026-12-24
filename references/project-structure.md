# 项目结构与资料生命周期

项目中的资料按执行顺序分成运行时核心、按需证据和资源输入三层。运行时核心说明怎样定位和修改 EXE/DLL 文本链。案例与来源页提供具体证据。资源目录保存脚本和归档候选，只有运行时输入未明时才查询。

## 目录分布

| 路径 | 用途 |
|---|---|
| SKILL.md | AI 执行入口、任务范围和证据规则 |
| references/exe-encoding-change.md | EXE/DLL 编码故障与补丁边界决策 |
| references/ai-investigation-workflow.md | 目标版本调查阶段与阶段产物 |
| references/runtime-*.md | 调用追踪、Win32 字符边界、补丁与回归 |
| references/runtime-core/ | 默认运行时主线、故障路由和阶段门 |
| references/input-layer/ | 输入文件、脚本、归档和资源工具附录 |
| references/runtime-cases/ | 固定作品或构建的运行时补丁案例 |
| references/implementation-notes/ | 公开实现、工具与版本级观察 |
| references/engine-routes/ | 已识别项目或运行时的补充路线 |
| references/local-library/ | 主题改写、来源索引和维护入口 |
| references/source-notes/ | 网页正文摘录与固定提交资料卡片 |
| references/resource-candidates.md | GARbro 资源输入候选索引，按实际输入需要查询 |
| references/iteration/ | 成功版本记录和按运行时路线汇总的适配经验 |
| sources/ | GARbro 结构数据和网站来源状态 |
| scripts/ | 来源归档、目录生成、文档审计、实战记录和完整性校验 |
| examples/ | 自编 Win32 编码、字形和绘制实验 |

## 日常阅读路径

1. 从 [EXE/DLL 运行时核心](runtime-core/README.md)和 [EXE 编码改动决策](exe-encoding-change.md)确定故障层。
2. 按 [AI 实战流程](ai-investigation-workflow.md)固定目标文件，并沿同一条可见文本追踪 decoder、长度、测宽、字形与绘制。
3. 按调用证据查具体[运行时案例](runtime-cases/README.md)。只有需要比较实现或识别托管项目时，才查[实现笔记](implementation-notes/README.md)或[项目路线](engine-routes/README.md)。
4. 运行时调查遇到真实输入缺口时，再进入[输入来源附录](input-layer/README.md)。
5. 真实游戏通过回归后，运行[自动迭代记录](iteration/README.md)，把经验写入作品记录和运行时适配页。

## 来源资料和失效处理

每个来源由 source-records.json 记录原始网址、状态和内容校验。可读网页正文、固定提交内容或不可访问状态写入平铺的 Markdown 来源卡片。主题文档保留人工改写的结论，来源卡片负责追溯出处。

来源暂时不可访问时，已有本地资料卡片保留并标记状态。下次刷新重新尝试来源地址。日常阅读通过本地 Markdown 完成。

## 维护命令

完整刷新来源并重建索引

    python -B scripts/refresh_local_library.py --workers 8 --refresh

检查目录与实战记录

    python -B scripts/build_catalog.py check
    python -B scripts/verify_project.py

自动迭代将成功经验写入 references/iteration/experience-records.json 和对应的 Markdown 记录／运行时路线适配页。资源输入索引由 GARbro 目录脚本生成，来源卡片由来源归档脚本维护。

