# 实战经验自动迭代

这条流程把一次真实游戏中通过回归的 EXE/DLL 文本编码修改保存为可复核的版本经验。机器记录、作品级 Markdown 和按运行时路线汇总的适配页是经验库的三个输出。

失败、阻断或只完成部分路径的实战，使用 [运行时观察库](observations/README.md) 单独保存。观察会进入后续 review，但不会被误写成成功兼容经验。

## 提交流程

### 1. 准备带文件指纹的草稿

在游戏目录或工作报告目录运行 prepare。目标文件只读取并计算 SHA-256。

    python -B scripts/record_runtime_experience.py prepare --engine "MAGES" --game-title "游戏标题" --engine-version "版本" --architecture x86 --verified-at 2026-12-24 --target game.exe "主程序" --target data/start.scx "实际参与的文本输入" --output success-report.json

### 2. 填写真实运行时结果

补全目标版本或构建标签、原文与译文编码、内部表示、decoder、输入／内部／测宽／绘制长度、字体、绘制路径、补丁方式、适用边界和通过的回归项。validate 和 apply 都会重新核对目标 EXE/DLL 的 SHA-256，文件被替换后必须重新 prepare。

登记两类本地证据文件

- runtime-trace 证明目标 EXE/DLL 的实际运行时路径。
- game-regression 证明目标游戏的实际回归结果。

每项 validation 需指向已登记的 game-regression 文件。运行时轨迹、截图、日志或回归报告保存在工作目录中，再填写报告路径。

### 3. 校验并应用

    python -B scripts/record_runtime_experience.py validate --input success-report.json
    python -B scripts/record_runtime_experience.py apply --input success-report.json

validate 会确认报告字段、证据文件存在和校验结果，并写入证据 SHA-256。apply 会再次核对证据内容，再原子写入 experience-records.json，生成 records 下的作品记录和 adapters 下的运行时路线适配页，最后运行项目校验。

遇到同一目标构建时，记录按运行时路线标签、作品、版本、架构、文件作用和 SHA-256 去重。修订已有记录时显式使用 --replace。

## 后续查询

按目标文件指纹查询历史路线

    python -B scripts/record_runtime_experience.py match --target game.exe "主程序"

exact 表示提交文件集合与历史记录相同。partial 表示只匹配一部分目标文件。命令输出匹配记录的 decoder、长度、字体、绘制、适配摘要、复用条件和限制，便于 AI 直接形成下一步检查清单。两种结果都要复核当前调用链、文件作用和功能范围，再决定路线是否适用。

生成只读的适配审查清单

    python -B scripts/record_runtime_experience.py review --target game.exe "主程序" --output runtime-adaptation-review.json

review 会把匹配结果整理成目标文件指纹、decoder、四类长度、字体／绘制路径、适用条件、限制、已知失败边界和当前回归清单。它不会把匹配记录直接当作当前版本已经兼容。没有匹配记录时，输出会回到版本指纹、运行时追踪和成功后提交三个动作。

如果目标文件只匹配失败或未完成观察，review 会把观察放在 observations 字段，并把首个错误边界和下一步调查动作列入清单。先补足运行时证据，再决定修改或提交成功记录。

## 输出文件

- [机器可读经验](experience-records.json)保存记录数据源。
- [版本实战记录](records/README.md)索引单个游戏构建的结果。
- [运行时路线适配页](adapters/README.md)汇总同一运行时名称下的独立实战记录。
- [运行时观察库](observations/README.md)保存失败、阻断和未完成路径。
- [观察报告模板](observation-template.json)提供机器可读字段结构。

新引擎名称可直接提交。第一次成功只形成版本级记录，两个以上不同作品或版本独立通过后，适配页才标为候选复用。适配页仍要求再次匹配目标文件 SHA-256 和运行时条件。

自动迭代只更新运行时记录与适配页。格式索引、公开实现页和来源卡片由各自资料流程维护，实战记录保存在独立适配目录。review 只读取经验库并生成复核清单，prepare、validate、apply 才会改变经验库。

apply 是 Skill 的自动更新入口。它在证据文件哈希复核通过后原子更新机器记录、作品级 Markdown、运行时路线适配页和项目索引。它不会把一个版本的成功路线直接写成所有作品通用规则，适配等级由独立作品或版本记录自动计算。

## 成功记录字段

- 目标游戏、运行时版本或构建标签、架构、验证日期和参与文件指纹。
- 原始编码、译文编码、内部表示、实际 decoder 和补丁方法。
- 输入、内部、测宽和绘制长度单位。
- 字体或 glyph 路径、测宽与最终绘制接口。
- 已通过的回归项目、证据文件及证据 SHA-256。
- 限制条件、复用触发条件和已确认的失败边界。

教程、公开实现、工具输出和示例 harness 可作为调查来源。成功记录需要目标文件指纹、运行时调用证据和目标游戏回归共同支持。

