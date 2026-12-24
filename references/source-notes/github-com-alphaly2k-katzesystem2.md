# GitHub - Alphaly2K/KatzeSystem2: An open-source reimplementation of VN Engine CatSystem2 · GitHub

## 资料卡片

- 原始网址：https://github.com/Alphaly2K/KatzeSystem2
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T07:05:53.105899+00:00
- 内容校验：b4573ad653a3ea1e58ccdd960d2eeda787d15464f280171d377d1598c70623fc

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/catsystem2-utf8-transplant.md](../implementation-notes/catsystem2-utf8-transplant.md)
- [references/sources.md](../sources.md)

## 提取内容

Latest commit
History
1,255 Commits
.cargo
crates/katze-system2-ffi
docs
examples
licenses
src
tests
tools
vendor
.gitattributes
.gitignore
AGENTS.md
Cargo.lock
Cargo.toml
GOAL.md
LICENSE
README.md
THIRD_PARTY.md
build.rs
KatzeSystem2
CatSystem2 2.6.1.90 的可嵌入运行库，提供 Rust 接口与版本化 C ABI。宿主提供资源、输入和设备服务；仓库另提供离屏运行示例及脚本检查工具。
需要 Rust 1.87 或更新版本。默认库构建无需 C 编译器；宿主按游戏需要接入电影解码器。下方离屏示例选择了可选的 MPEG 解码功能，该功能需要 C 编译器。
cargo test --locked --all-features
cargo build --locked --release -p katze-system2-ffi
cargo run --locked --release --features builtin-mpeg --example runprobe -- "$GAME_DIR"
cargo run --locked -p katze-script -- eval 2048 '1+2*3'
cargo run --locked -p katze-script -- inspect demo.cst
cargo run --locked -p katze-script -- native-calls ordinary scripts/
inspect 接受一个或多个文件，也可检查目录中的文件；输出读取数量与结构诊断数量。
native-calls 按指定宿主表批量统计 KCS 调用编号、参数字节数和调用点数量。
桌面宿主单独构建：cargo run --locked --release -p katze-desktop --bin window_startup -- "$GAME_DIR"。
示例使用 PATH 上的 ffmpeg 和 ffprobe 播放 WebM。设置 KATZE_FFMPEG_MOVIES=1 可让示例把其他电影也交给 FFmpeg。
嵌入运行库 · C ABI · 脚本参考 · 接口使用与实现范围 · 阶段进展 · 依赖许可证
项目采用 LGPL-2.1。
About
An open-source reimplementation of VN Engine CatSystem2
Resources
Readme
LGPL-2.1 license
Activity
Stars
7 stars
Watchers
0 watching
Forks
1 fork
Report repository
Releases
Packages
Contributors
Languages

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

