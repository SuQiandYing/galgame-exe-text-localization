# MAGES / 5pb

## 固定目标和 SCX 版本

记录游戏与引擎版本、EXE/DLL、MPK 和 SCX 的 SHA-256。现有 MagesTools 资料从 SC3 头、字符串表和返回地址表读取脚本。字符串 token 使用字符表映射，换行与结束标记有独立 token。先确认目标作品的 SCX 版本、表结构和字符映射是否与工具匹配。

## 从字符串表回到显示路径

把 SCX 字符串索引、token 序列和游戏内同一条对白关联。检查目标 EXE 如何载入脚本，字符表在哪里初始化，映射输出进入何种内部对象，后面由谁测宽、换行、查字形和绘制。不可表示字符或字符表缺项需要分别记录，不能把字符表 writer 扩展当成通用 UTF-8 decoder。

写回副本后比较字符串区、偏移和返回地址。长译文要检查表迁移、分支控制流、语音位置和存档。

## 实战范围

公开 MAGES hook 资料只覆盖声明的 Steam 版 Steins;Gate 观察入口。其它作品、平台和 SCX 代际需要重新固定版本并跟踪实际调用。测试对白、姓名、选项、历史、自动播放、Ruby、日文原文和长文本。

## 来源

- [MAGES 传统引擎路线](../../implementation-notes/legacy-engine-routing.md)
- [MagesTools 固定提交](https://github.com/fengberd/MagesTools/tree/3b73030ab6046fca64aa3850682e7c5d82d34bdf)
- [MAGES hook 固定提交](https://github.com/casept/mages-hook/tree/6f0a9854d6f1d50acd61e89bdf5da96c4bd654c8)

