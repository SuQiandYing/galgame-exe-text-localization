# 传统与专用引擎调查路由

这份页面把近期固定版本的工具、脚本解析器和运行时补丁案例整理成一张调查路由表。它用于缩短识别时间，不能把一个工具支持的资源格式升级成所有作品都能直接汉化的运行时结论。

## 使用规则

先按文件魔数和目标程序的实际读取调用确认候选路线，再使用表中的工具做副本提取。每条路线都要分别确认脚本对象、文本解码、长度单位、测宽、字体和绘制。工具能重建文件时，只能说明容器结构仍然可读。运行时是否加载译文，要回到目标 EXE/DLL 的调用链验证。

## 快速路由表

| 观察到的文件或调用 | 候选路线 | 已知的本地资料 | 变长和控制流 | 下一步 |
|---|---|---|---|---|
| *.scx、文件头 SC3、MPK 归档 | MAGES / 5pb | MagesTools 的 SCX reader 把字符串表当作 32 位偏移表，文本由 token、换行标记和终止标记组成。字符通过游戏字符表映射到双字节 token | writer 会把新字符串写到新位置并回填字符串表。代码页、字符表容量和未识别 token 仍需按版本确认 | 保存 SCX 头、字符串表地址、字符表来源和每条 token 的边界，再测试角色名、对白、Ruby 或控制 token |
| *.csx、CSXTool 能识别、conststr 区段 | EntisGLS / Cotopha | 1.x 脚本把字符串字面量放在 image 区段。2.x 到 3.x 使用 conststr 区段。工具提供抽取和写回模式 | 工具输出新的 CSX 文件，但公开 README 没有给出目标程序的测宽或跳转重定位规则 | 先按版本选择 CSXTool 或 CSXToolPlus，比较写回前后的区段和引用，再跟到原版 decoder、测宽和 glyph |
| *.pack、*.dpng、version.dll 代理抽取 | QLIE | RxQLIE 的固定提交通过 version.dll 和 TStream 观察封包，README 只明确适配《Happy Live, Show Up!》。另一工具只覆盖 QLie *.pack 和 DPNG 图像 | 公开资料没有给出对白脚本的长度或控制流规则 | 先确定 pack 版本和资源键，验证是否存在 AST/脚本文本，再单独追踪运行时文本对象。不要把 DPNG 图像转换当成文本支持 |
| *.ast、Artemis 资源、Lua 坐标表 | Artemis | TroubleDays 工具说明了 AST 场景块、text 数据块、角色名与台词的组织方式。ArtemisFgComposer 处理立绘 PNG 元数据或 Lua 坐标表。两份资料的测试作品范围不同 | AST 文档没有承诺任意长度的脚本重建，立绘合成工具也不处理对白 decoder | 记录 AST 版本、变量插值、控制命令和脚本载入顺序，再确认文本对象是否来自 AST、Lua、外部表或原生模块 |
| *.rio、对象树和 RugpOcean | rUGP | rugptools 的固定提交主要查看初版 DVD《MLA》的 RIO 对象树、背景和对象数据，项目 README 明确说明其它版本可能不工作 | 没有公开可复用的对白长度和运行时 decoder 结论 | 先确认 RIO 版本和对象类型，定位文本对象后再记录字符边界、字体 charset 和绘制 API |
| *.cpk、sn.bin、*.xtx | Yeti / Regista | VNTools 路线明确支持 sn.bin 抽取与重建，并重定位 jump、switch 和 choice 目标。XTX 可作为字体图集调查入口 | 译文可变长，但结论属于 VNTools 覆盖的脚本格式。运行时 decoder 和字体测宽仍需实调 | 保存脚本重建报告、目标跳转数量和 XTX 通道信息，回归跳过、选择、自动播放和存档 |
| *.hcb、*.nvsg | FVP | VNTools 将 HCB 视为栈式字节码，字符串单条最多 254 字节，并重定位 jump、call、条件跳转和函数指针。字符表与替代字形是独立步骤 | 变长受格式上限限制。替代字形路线只支持字符表覆盖的字节位 | 逐条检查增长、截断、字符替换报告，确认自定义字体与脚本字符表一一对应 |
| *.wsc、WIPF 图片 | AdvHD / WillPlus | VNTools 明确支持脚本重建并迁移 jump 和 conditional block，图片需要另行重建 | 变长控制流迁移属于该工具支持的 WSC 格式，不能推广到其它 WillPlus 版本 | 把脚本迁移和 WIPF 图像透明度验收分成两份报告 |
| Scene.pck、Gameexe.dat、*.dbs | SiglusEngine | VNTools 将场景文本按字符串编号处理，CD_TEXT 与 CD_NAME 分开。DBS 有 encoding 字段，Scene 文本按 UTF-16 语义处理 | 字符串表改变时字节码可以保持不动，但实际版本仍要确认表项和控制码 | 先建立字符串编号到场景指令的映射，再检查 Unicode、DBS 编码、G00 字形和语音关联 |
| *.csx 或解密后 XML、特定 glyph hook | Entis GLS 个案 | 运行时案例库记录一个固定补丁中的解密配置、松散资源覆盖和 glyph hook | 该案例没有证明通用 decoder 已变成 GBK 或 UTF-8 | 把解密层、资源覆盖层和 glyph 层分别复测，不把 glyph hook 记成文本编码成功 |
| QLIE、Favorite、G1WIN、SystemC、rUGP 等固定补丁 | 运行时个案 | [运行时补丁案例库](../runtime-cases/README.md)按活动 hook、注释代码、缺陷和证据缺口逐页记录 | 个案只适用于记录的作品和构建 | 复制报告中的文件哈希、调用点和回归矩阵，不能只复制引擎名 |

## MAGES SCX 的可执行调查要点

固定版本的 MagesTools 会先检查 SC3 头和一个零字节，再读取字符串表与返回地址表。字符串表的每项是 32 位偏移，偏移指向一组 token。文本 token 通过字符表把两个字节映射到字符，换行和终止分别使用独立 token。这个结构意味着译文长度变化首先影响字符串数据和字符串表偏移，是否影响其它表要由目标版本的写回结果与运行时读取确认。

工具的写回逻辑按原字符串的文本 token 顺序替换译文，遇到字符表中不存在的字符会失败。它不会替换未知 token，也不会把无法映射的字符静默变成问号。实战报告应保存字符表、失败字符列表和每个字符串的新旧字节长度。

## EntisGLS 版本分流

先用文件结构或工具版本判断脚本属于 1.x 还是 2.x 到 3.x。1.x 的字符串位于 image 区段，2.x 到 3.x 的字符串位于 conststr 区段。两个版本使用不同的抽取器入口，不能先按同一种字符串表写回。工具生成 Script.new.csx，因此要保留原脚本、生成脚本和区段差异，并确认游戏是否从松散脚本、归档还是解密后的临时文件加载。

## 资料缺口的处理

Bruns、N2System、Nitroplus 专用运行时和部分 Artemis/QLIE 变体目前没有进入本页的版本级兼容结论。遇到这些名称时使用通用调查流程，先抓文件读取、解密后脚本边界和显示前文本对象。只有找到固定提交源码、目标程序实调或完整成功报告，才新增具体路由。

## 证据等级

| 等级 | 资料 | 可以写入 Skill 的内容 |
|---|---|---|
| 格式入口 | 工具 README、文件树、归档 reader | 文件候选、提取命令和版本范围 |
| 脚本写回 | 解析器和 writer 的固定提交 | 字符串边界、表偏移、可变长或重定位行为 |
| 运行时个案 | 固定游戏补丁源码或教程调用链 | 该构建的 decoder、字体或绘制局部路径 |
| 版本实测 | 目标文件哈希、完整调用轨迹和回归矩阵 | 指定构建的兼容路线 |
| 候选复用 | 多个不同作品或版本独立通过 | 引擎级候选路线，使用前仍要匹配哈希和条件 |

## 固定来源

- [MagesTools 固定提交](https://github.com/fengberd/MagesTools/tree/3b73030ab6046fca64aa3850682e7c5d82d34bdf)
- [MAGES SCX reader](https://github.com/fengberd/MagesTools/blob/3b73030ab6046fca64aa3850682e7c5d82d34bdf/MagesLib/Script/SCXReader.cs)
- [MAGES SCX string parser](https://github.com/fengberd/MagesTools/blob/3b73030ab6046fca64aa3850682e7c5d82d34bdf/MagesLib/Script/SCXString.cs)
- [MAGES text token](https://github.com/fengberd/MagesTools/blob/3b73030ab6046fca64aa3850682e7c5d82d34bdf/MagesLib/Script/Tokens/TextToken.cs)
- [RxQLIE 固定提交](https://github.com/ZQF-ReVN/RxQLIE/tree/df8e2bde6ce18504757c4c145103937d852ec6ac)
- [QLIE pack tools 固定提交](https://github.com/ShadowGiraffe1333/qlie-pack-tools/tree/d70f14bf4974e62f2d1131eab568f8e0c0eeecb8)
- [TroubleDaysModdingUtilities 固定提交](https://github.com/aerodevxp/TroubleDaysModdingUtilities/tree/1821e46f23dfcb4b274be0a01fd9800c3df8766b)
- [ArtemisFgComposer 固定提交](https://github.com/EienTokei/ArtemisFgComposer/tree/56552052765642cb9c1f876db409156654b34407)
- [EntisGLS Tools 固定提交](https://github.com/crskycode/EntisGLS_Tools/tree/ccc67f537f56302fedae91b12ad8eff5ce8b4d62)
- [rUGP Tools 固定提交](https://github.com/osmium76/rugptools/tree/3ff587416e41eeeee7122fb122c90f7a36c409dd)
- [arc_unpacker 固定提交](https://github.com/vn-tools/arc_unpacker/tree/215154430ec138e7228b138c57940538017520a0)

