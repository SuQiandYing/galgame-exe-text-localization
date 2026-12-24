# Artemis Engine

## 先确认场景输入

记录游戏版本、主 EXE/DLL 哈希、资源包哈希、AST 头字段和场景加载顺序。工具材料覆盖 AST 场景块、文本块、角色名、立绘 PNG 元数据和 Lua 坐标表。不同工具分别支持场景与图像路线，不能互相替代。

## 从台词追踪到 renderer

选一段稳定复现的对白，比较 AST 中的原始文本块、运行时加载缓冲区和显示对象。确认脚本是直接加载、解密后加载，还是先生成缓存。沿实际 caller 追踪变量插值、控制命令、文本 decoder、字符边界、测宽、字体和最终绘制。

如果目标使用自绘字符图集，继续追踪文本字符到 glyph 索引、advance、换行表和缓存键。立绘合成只验证图像层，不能作为对话编码证据。

## 修改与回归

脚本重建要保留 AST 控制块、变量、条件和文本 token，并确认目标 EXE 确实读取重建文件。分别测试对白、角色名、选择、自动播放、历史、Ruby、长译文和立绘覆盖。

## 来源

- [Artemis AST 与脚本路线](../../implementation-notes/legacy-engine-routing.md)
- [TroubleDaysModdingUtilities](https://github.com/aerodevxp/TroubleDaysModdingUtilities/tree/1821e46f23dfcb4b274be0a01fd9800c3df8766b)
- [ArtemisFgComposer](https://github.com/EienTokei/ArtemisFgComposer/tree/56552052765642cb9c1f876db409156654b34407)

