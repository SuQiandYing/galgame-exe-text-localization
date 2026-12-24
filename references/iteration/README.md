# 实战经验自动迭代

使用 Skill 时，AI 在开工前按文件指纹和角色运行 `review`。真实游戏回归通过后，AI 准备报告、绑定证据、更新版本经验和引擎适配页。已启用同步的副本在 `apply` 完成项目校验后自动提交并推送到 GitHub。

失败、阻断或只完成部分路径的实战进入[运行时观察库](observations/README.md)。观察记录留在本地，供下一次 `review` 使用。

## 提交流程

### 1. 准备带文件指纹的草稿

下列命令从 Skill 根目录运行，示例游戏和报告位于仓库外的 `D:/Games/Example`。按本次实战填写目标、角色和验证日期。`prepare` 读取目标并计算 SHA-256。

    python -B scripts/record_runtime_experience.py prepare --engine "MAGES" --game-title "游戏标题" --engine-version "版本" --architecture x86 --verified-at 2026-12-24 --target "D:/Games/Example/game.exe" "主程序" --output "D:/Games/Example/success-report.json"

### 2. 填写真实运行时结果

补全目标版本或构建标签、原文与译文编码、内部表示、decoder、输入／内部／测宽／绘制长度、字体、绘制路径、补丁方式、适用边界和通过的回归项。validate 和 apply 都会重新核对目标 EXE/DLL 的 SHA-256，文件被替换后必须重新 prepare。

登记两类本地证据文件

- runtime-trace 证明目标 EXE/DLL 的实际运行时路径。
- game-regression 证明目标游戏的实际回归结果。

每项 validation 需指向已登记的 game-regression 文件。运行时轨迹、截图、日志或回归报告保存在工作目录中，再填写报告路径。

### 3. 校验并应用

    python -B scripts/record_runtime_experience.py validate --input "D:/Games/Example/success-report.json"
    python -B scripts/record_runtime_experience.py apply --input "D:/Games/Example/success-report.json"

validate 会确认报告字段、证据文件存在和校验结果，并写入证据 SHA-256。apply 会再次核对证据内容，再原子写入 experience-records.json，生成 records 下的作品记录和 adapters 下的运行时路线适配页，最后运行项目校验。

同一目标构建按引擎、作品、版本、架构、文件作用和 SHA-256 去重。相同报告重复执行会返回 `already-recorded` 并检查待推送的提交。修订已经验证的记录时显式使用 `--replace`。

## GitHub 同步

### 在新克隆的副本中启用

同步开关保存在本仓库的 `.git/config`。新副本默认使用本地模式。确认当前分支为 `main`，Git 已配置提交身份和仓库写入权限。以下示例绑定本项目的 HTTPS 地址，`origin` 的拉取与推送地址都应和绑定值一致。

    git remote -v
    git config --local skill.experienceRemote https://github.com/SuQiandYing/galgame-exe-text-localization.git
    python -B scripts/record_runtime_experience.py sync

`apply` 只提交 `experience-records.json` 和本次生成的 `records/`、`adapters/` 下的 Markdown。新同步记录中的目标与证据路径使用序号和文件名，保留文件角色及 SHA-256。原始路径保存在本地的 `success-report.json`，复验时使用这份报告。摘要、来源与备注按填写内容同步，填写时使用可共享的描述和链接。

### 核对结果和重试

读取输出的 `record_id`、`sync.status` 和 `sync.commit`。同步以本地 Git 提交作为重试依据。`sync` 可以脱离原游戏目录执行。

| sync.status | 结果 | 下一步 |
|---|---|---|
| `pushed` | 已推送并核对远端提交号 | 向用户报告记录 ID 和提交号 |
| `up-to-date` | 本地和远端指向同一提交 | 使用返回的提交号 |
| `local-only` | 当前副本仅更新本地经验 | 需要同步时在该副本启用 Git 配置 |
| `pending` | 本地提交已保存，远端同步待确认，退出码为 2 | 查看 `sync.reason` 并在问题解决后补推 |

网络恢复后可等待下一次 `apply` 自动补推，也可运行以下命令。它会先核对远端提交号，因此重复执行可以确认上一次推送是否已经送达。

    python -B scripts/record_runtime_experience.py sync

远端已前进、目标地址变化或本地夹有其他提交时，先用 `git status -sb`、`git remote -v` 和 `git log --oneline --graph --all` 核对分支，处理差异后再运行 `sync`。若 `apply` 在提交前发现经验库有手工改动，先处理这些改动，再用原报告重跑 `apply`。需要切回纯本地模式时运行 `git config --local --unset skill.experienceRemote`。

## 后续查询

按目标文件指纹查询历史路线

    python -B scripts/record_runtime_experience.py match --target "D:/Games/Example/game.exe" "主程序"

exact 表示提交文件集合与历史记录相同。partial 表示只匹配一部分目标文件。命令输出匹配记录的 decoder、长度、字体、绘制、适配摘要、复用条件和限制，便于 AI 直接形成下一步检查清单。两种结果都要复核当前调用链、文件作用和功能范围，再决定路线是否适用。

生成只读的适配审查清单

    python -B scripts/record_runtime_experience.py review --target "D:/Games/Example/game.exe" "主程序" --output "D:/Games/Example/runtime-adaptation-review.json"

`review` 会把匹配结果整理成目标文件指纹、decoder、四类长度、字体／绘制路径、适用条件、限制、已知失败边界和当前回归清单。若文件指纹未命中，但实际加载模块和调用路径已确认引擎，查阅[同引擎实战适配页](adapters/README.md)。例如，旧版本曾在测宽前解码，就在当前版本对照测宽前后的字节和字符数，按实测结果定位本次修改点。

如果目标文件只匹配失败或未完成观察，review 会把观察放在 observations 字段，并把首个错误边界和下一步调查动作列入清单。先补足运行时证据，再决定修改或提交成功记录。

## 输出文件

- [机器可读经验](experience-records.json)保存记录数据源。
- [版本实战记录](records/README.md)索引单个游戏构建的结果。
- [运行时路线适配页](adapters/README.md)汇总同一运行时名称下的独立实战记录。
- [运行时观察库](observations/README.md)保存失败、阻断和未完成路径。
- [观察报告模板](observation-template.json)提供机器可读字段结构。

新引擎名称可直接提交。第一次成功只形成版本级记录，两个以上不同作品或版本独立通过后，适配页才标为候选复用。适配页仍要求再次匹配目标文件 SHA-256 和运行时条件。

## 成功记录字段

- 目标游戏、运行时版本或构建标签、架构、验证日期和参与文件指纹。
- 原始编码、译文编码、内部表示、实际 decoder 和补丁方法。
- 输入、内部、测宽和绘制长度单位。
- 字体或 glyph 路径、测宽与最终绘制接口。
- 已通过的回归项目、证据文件及证据 SHA-256。
- 限制条件、复用触发条件和已确认的失败边界。

教程、公开实现、工具输出和示例 harness 可作为调查来源。成功记录需要目标文件指纹、运行时调用证据和目标游戏回归共同支持。

