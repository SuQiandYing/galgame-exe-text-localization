# 运行时失败与未完成观察

这里保存目标 EXE/DLL 在实战中出现的失败、阻断或只完成部分路径的观察。它记录首个错误边界和下一步调查动作，供后续 review 查询。

观察记录不会进入成功经验库，也不会生成运行时路线适配结论。只有修复观察中的错误边界，并在真实游戏中完成回归后，才使用成功记录流程写入 experience-records.json。

## 使用流程

    python -B scripts/record_runtime_experience.py prepare-observation --engine "Native Win32" --game-title "游戏标题" --engine-version "版本或构建标签" --architecture x86 --observed-at 2026-12-24 --status partial --target game.exe "主程序" --output runtime-observation.json

填写现象、最后一个正确边界、首个错误边界、decoder、四类长度、字体／绘制观察、证据文件和下一步动作，然后运行：

    python -B scripts/record_runtime_experience.py validate-observation --input runtime-observation.json
    python -B scripts/record_runtime_experience.py apply-observation --input runtime-observation.json

validate-observation 和 apply-observation 都会重新核对目标文件 SHA-256，并校验证据文件。目标文件或证据文件变化后，必须重新生成或更新观察报告。

## review 中的使用方式

按目标文件运行 review 时，匹配的观察会出现在 observations 字段。AI 先读取首个错误边界和下一步调查，再继续追踪运行时。观察记录本身不能替代目标版本的成功回归。

