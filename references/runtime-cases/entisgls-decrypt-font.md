# Entis GLS 解密后配置注入与 glyph hook

## 固定来源

来源为 [regomne/chinesize 的 entis_gls/hook_proj](https://github.com/regomne/chinesize/tree/0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f/entis_gls/hook_proj)，固定提交 `0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f`。目标源码中的 XML 标题和路径属于单个 Entis GLS 游戏补丁。没有本项目对目标商业 EXE 的独立哈希和实跑截图。

## 解密后数据流

`on_dec_ready` 保存解密缓冲区指针。`on_dec_complete` 将内置 UTF-8 XML 配置复制回该缓冲区，换行转为 CRLF，并把 EAX 改为写入后的字节数。活动 hook 表把这两个函数安装到主模块固定 RVA `0x3f5374` 和 `0x3f538f`。内置 XML 指向 `cn` 松散目录、`patchcn.noa` 等归档，并设置保存目录与显示参数。这个 call-site 是解密后配置/资源加载路径，不是对话 decoder。

## 字体和 glyph 路径

活动 `CreateFontIndirectA` hook 将 charset 设为 `0x86`、字体名设为 SimHei 并缩小高度。活动 `GetGlyphOutlineW` hook 把特定 Unicode 字符 `U+50D5` 改为 `U+6211`。`CreateWindowExW` 标题替换在安装表中注释。

## 证据边界

该案例说明 Entis GLS 的补丁可以在解密后的配置层接入文件/归档覆盖，也可以在 glyph 查询处做版本特定映射。它没有显示 `MultiByteToWideChar`、`TextOut` 或私有脚本 tokenizer 的活动 hook。实测时要继续追踪脚本字符串的编码、长度单位、字体 atlas/outline、测宽和最终 draw，并检查 XML 写回缓冲容量和原始解密数据生命周期。

