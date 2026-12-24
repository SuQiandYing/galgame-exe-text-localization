# Bruns / Belisama 资源与 GDI 文本调查路线

这页整理固定 MeguLit 提交中 Bruns profile 和原始引擎服务的观察。资料支持场景文件识别、解码和候选文本调用链，目标商业 EXE 仍需按版本重新确认。

## 已确认的资料层

- scene/*.bso 使用 EENC 或 EENZ 标记。profile 从头部字段派生 key，对正文做 XOR 解码，EENZ 还经过 inflate。
- 场景语法是类似 Lisp 的 Shift-JIS 文本。send-string 承载台词，wait-w 控制交互等待，[$Xname$K] 识别说话者，$N 表示行结束。
- 第三方读取路径把文本送入 GDI 显示，并包含独立的对话可见性恢复分支。窗口隐藏、恢复和普通对话可能经过不同调用路径。

## 目标版本调查顺序

1. 先确认 EENC/EENZ 头部和 key 派生结果，再判断正文是否成功解码。
2. 保留 Lisp 命令、$ 样式/颜色控制码和行结束标记，建立文本对象到 send-string 的映射。
3. 从 send-string 跟到 GDI A/W 入口，记录实际 code page、输入指针和长度参数。同步核对 GetTextExtentPoint 或引擎宽度函数。
4. 分别回归普通对白、角色名、等待、隐藏窗口、恢复窗口和 backlog。
5. 先验证字体中的中文字形与 advance，再决定是否修改脚本编码或字体层。

## 证据边界

这份资料支持 Bruns 场景结构和第三方捕获路线。它没有提供目标游戏 EXE 的文件哈希、固定 RVA 或跨作品通用的中文 decoder。实战报告要分开记录脚本解码、GDI 测宽、绘制长度、字体字形和窗口可见性。

## 固定来源

- [MeguLit Bruns profile](https://github.com/ilynthn/MeguLit/blob/24523580a76f225ae1be14a30c8a8346650efc7c/core/profiles/engines/bruns.cjs)
- [MeguLit Bruns original-engine service](https://github.com/ilynthn/MeguLit/blob/24523580a76f225ae1be14a30c8a8346650efc7c/services/original-engines/bruns.cjs)
