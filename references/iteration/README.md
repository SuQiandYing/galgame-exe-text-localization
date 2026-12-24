# 实战经验自动迭代

开工前按文件指纹和角色运行 `review`。真实游戏回归通过后，必须在交付前自动完成报告校验、正式入库、精确回查、推送和远端核验。游戏测试可以在私有桌面和独立目录中进行，经验命令统一使用本次加载的正式技能仓库。

失败、阻断或只完成部分路径的实战进入[运行时观察库](observations/README.md)。观察记录留在本地，供下一次 `review` 使用。

## 提交流程

### 1. 准备带文件指纹的草稿

在本次加载的 `SKILL.md` 所在目录执行第一行，保存脚本的绝对路径。后续命令即使在游戏工作目录也使用同一脚本。下方 PowerShell 示例中，`$target` 指向原始目标，`$report` 和 `$review` 指向仓库外的本地报告与复核清单。填写实际目标、角色和验证日期。`prepare` 读取目标并计算 SHA-256。

    $recorder = (Resolve-Path -LiteralPath './scripts/record_runtime_experience.py').Path
    python -B $recorder prepare --engine "MAGES" --game-title "游戏标题" --engine-version "版本" --architecture x86 --verified-at 2026-12-24 --target $target "主程序" --output $report

### 2. 填写真实运行时结果

补全目标版本或构建标签、原文与译文编码、内部表示、decoder、输入／内部／测宽／绘制长度、字体、绘制路径、补丁方式、适用边界和通过的回归项。validate 和 apply 都会重新核对目标 EXE/DLL 的 SHA-256，文件被替换后必须重新 prepare。

登记两类本地证据文件

- runtime-trace 证明目标 EXE/DLL 的实际运行时路径。
- game-regression 证明目标游戏的实际回归结果。

每项 validation 需指向已登记的 game-regression 文件。运行时轨迹、截图、日志或回归报告保存在工作目录中，再填写报告路径。

### 公开内容检查

- 真实路径只写入本地报告的 `target_files[].path`、`evidence[].path` 和 `validation[].evidence`。发布时自动生成 `target-0001`、`evidence-0001` 形式的编号，验证项引用同一证据编号。复验依赖本地报告和原件。
- 逐项检查正文、标题、版本、角色、运行时说明、适配条件、回归名称、失败边界、来源和备注。保留公开作品信息、技术现象和结论。省略机器名、账户、目录名、文件名、会话标识及原始命令输出。来源使用公开网页，避免凭据、查询参数和私人地址。
- 例如，译文编码写成“构建时以 UTF-8 读取译文，严格编码为 GBK（CP936）”。适用范围写成“验证覆盖首章开篇的 19 条译文”。实际脚本和截图的位置仅供本地核对。
- 脚本发现可疑内容时会指出字段。将该字段改写成可复用的技术描述，再校验并应用。发现旧版待推提交携带本机信息时先停止发布，逐条处理待推历史。

### 3. 校验、入库并自动推送

    python -B $recorder validate --input $report
    python -B $recorder apply --input $report

`validate` 检查报告、目标与证据，写入证据 SHA-256。通过后继续执行 `apply`。已有校验完毕的报告可直接执行 `apply`。

`apply` 写入前检查 Git 仓库、分支、远端绑定和经验文件的工作区状态。随后复核证据，更新经验 JSON 和 Markdown，执行项目校验，按 `review` 使用的文件角色与 SHA-256 精确查回本次记录。通过后自动提交、推送并读取 `origin/main` 核对提交号。

同一目标构建按引擎、作品、版本、架构、文件作用和 SHA-256 去重。相同报告重复执行会返回 `already-recorded` 并检查待推送的提交。修订已经验证的记录时显式使用 `--replace`。

## GitHub 同步

### 正式仓库绑定

`apply` 和 `sync` 都要求技能根目录有 `.git`，分支为 `main`，本地 `skill.experienceRemote` 与 `origin` 的拉取和推送地址一致。检查失败时脚本以非零状态退出。返回正式技能目录，复用原报告重跑 `apply`。禁止为临时副本新建 Git 仓库或更改绑定来绕过检查。

首次安装正式仓库时，确认 Git 提交身份、写入权限和目标地址，再进行一次本地绑定。以下示例使用本项目的 HTTPS 地址。

    git remote -v
    git config --local skill.experienceRemote https://github.com/SuQiandYing/galgame-exe-text-localization.git
    python -B $recorder sync

`apply` 只提交 `experience-records.json` 和本次生成的 `records/`、`adapters/` 下的 Markdown。推送前逐个读取待推提交，检查消息和公开记录，并核对页面与生成结果一致。离线补推执行同样的检查。

### 核对结果和重试

交付时报告 `record_id`、`sync.status` 和 `sync.commit`。成功要求 `apply` 退出码为 0、`match=exact`，且远端提交核验通过。`sync` 可以脱离原游戏目录补推已有提交。单独执行 `sync` 无法确认某份报告已经入库。

| sync.status | 结果 | 下一步 |
|---|---|---|
| `pushed` | 已推送并核对远端提交号 | 向用户报告记录 ID 和提交号 |
| `up-to-date` | 本地和远端指向同一提交 | 使用返回的提交号 |
| `local-only`（旧版） | 正式迭代未完成 | 立即切回正式技能脚本，用同一报告执行 `apply` |
| `pending` | 本地提交已保存，远端同步待确认，退出码为 2 | 查看 `sync.reason` 并在问题解决后补推 |

远端 Git 命令失败时，脚本先重查远端，再对同一提交自动重试一次。若仍为 `pending`，读取 `reason`，修复可恢复原因，执行以下命令。重跑 `apply` 可确认本次记录的 ID 和精确匹配结果。若仍受阻，向用户报告原因和待推提交号。

    python -B $recorder sync
    python -B $recorder apply --input $report

远端已前进、目标地址变化或本地夹有其他提交时，先用 `git status -sb`、`git remote -v` 和 `git log --oneline --graph --all` 核对分支，处理差异后再运行 `sync`。若 `apply` 在提交前发现经验库有手工改动，先处理这些改动，再用原报告重跑 `apply`。

## 记录未完成的观察

将 `$observation` 指向仓库外的本地观察报告。`$recorder` 和 `$target` 沿用准备草稿时的设置。

    python -B $recorder prepare-observation --engine "Native Win32" --game-title "游戏标题" --engine-version "版本或构建标签" --architecture x86 --observed-at 2026-12-24 --status partial --target $target "主程序" --output $observation

填写可复现现象、最后一个正确边界、首个错误边界、decoder、四类长度、字体与绘制观察、证据和下一步调查动作。按[公开内容检查](#公开内容检查)整理正文，再执行以下命令。

    python -B $recorder validate-observation --input $observation
    python -B $recorder apply-observation --input $observation

两条命令都会复核目标和证据指纹。原件变化时更新本地报告并重新校验。观察库使用匿名编号，供 `review` 查找失败边界。修复后通过实机回归，再提交成功记录。

## 后续查询

按目标文件指纹查询历史路线

    python -B $recorder match --target $target "主程序"

exact 表示提交文件集合与历史记录相同。partial 表示只匹配一部分目标文件。命令输出匹配记录的 decoder、长度、字体、绘制、适配摘要、复用条件和限制，便于 AI 直接形成下一步检查清单。两种结果都要复核当前调用链、文件作用和功能范围，再决定路线是否适用。

生成只读的适配审查清单

    python -B $recorder review --target $target "主程序" --output $review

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
- 已通过的回归项目、匿名证据编号、证据类型及 SHA-256。
- 限制条件、复用触发条件和已确认的失败边界。

教程、公开实现、工具输出和示例 harness 可作为调查来源。成功记录需要目标文件指纹、运行时调用证据和目标游戏回归共同支持。

