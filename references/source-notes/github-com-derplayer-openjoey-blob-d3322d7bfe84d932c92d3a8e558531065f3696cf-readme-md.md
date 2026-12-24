# OpenJoey - Open Source reimplementation of Yu-Gi-Oh! - Power of Chaos

## 资料卡片

- 原始网址：https://github.com/derplayer/OpenJoey/blob/d3322d7bfe84d932c92d3a8e558531065f3696cf/README.md
- 实际读取地址：https://raw.githubusercontent.com/derplayer/OpenJoey/d3322d7bfe84d932c92d3a8e558531065f3696cf/README.md
- 来源类型：github-fixed-file
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:30.684738+00:00
- 内容校验：805f58b24a6169b90aa9e9b5bc80eb2660387a2db34ebe7690598584275a7f23

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/ai5-ai6-silky-yane-musica.md](../implementation-notes/ai5-ai6-silky-yane-musica.md)

## 提取内容

```markdown
# OpenJoey - Open Source reimplementation of Yu-Gi-Oh! - Power of Chaos
**OpenJoey**: a free, open source black-box re-implementation (NOT a decompilation) of the [Power of Chaos](https://yugioh.fandom.com/wiki/Yu-Gi-Oh!_Power_of_Chaos) game serires.
Powered by the yaneSDK engine for accurace reimplementation.

## Work in progress
This project is in the *very* early stages. There is still a long way to go before there's anything playable. 
Pull requests are always welcome.

## Discord/Contact
[Yu-Gi-Oh! Power of Chaos/Online modding discord](https://discord.com/invite/GAKKaJYwF7)

## What is yaneSDK?
TL;DR: Early 2000s free C++ engine for japanese indie devs that was also used for Power of Chaos games.

## What do i need to compile this project?
The "TEST" project file is for Code::Blocks. You will also need:
* Microsoft Visual C++ Toolkit 2003 (the SDKv3 has also support for VC++6/.NET/.NET2003 and BCC5.5/BCB5/6!, look in yaneSDK\ProjectFiles folder)
* Microsoft Platform SDK (older one that plays nice with Visual C++ Toolkit 2003)
* Microsoft DirectX SDK (yaneSDK has support for DX3 up to DX8) - this project assumes the usage of DX 6.1 or higher

or...
* Just use Visual Studio .NET 2003 (VC7.1) with everything preinstalled.

## Untouched yaneSDK source code
Raw untouched source code is in misc folder. (v1-v5)
The engine is used in way more games (mostly older visual novels).
YaneSDK can also be compiled in lib mode.

# Where was yaneSDK used?
It was also used by other japanese games in early 00's (way too many to count, most confirmed ones are visual novels) and is used even to this day for some VNs.

## Documentation
[Official YaneSDK Homepage](https://bm98.yaneu.com/yaneSDK.html).
There is also a [gamedev programming book series](https://www.amazon.co.jp/Windowsプロフェッショナルゲームプログラミング-やね-うらお/dp/479800314X) on it how to use the engine (but in japanese only).

## Legal disclaimers
* This project is not affiliated with or endorsed by KONAMI or KABUSHIKI KAISHA SHUEISHA in any way. Yu-Gi-Oh! is a trademark of KABUSHIKI KAISHA SHUEISHA.
* This project is non-commercial. The source code is available for free and always will be.
* OpenJoey is nowhere near playable yet, but when it is and you want to play with it,
  you will need to have a legally acquired installation of one of those games. OpenJoey uses data files from the original games. 
* This is a blackbox re-implementation project. The code in this project was written based on reading data files, 
  and observing the game running. For engine functionality, the public domain library yaneSDK was used.
  I believe this puts the project in the clear, legally speaking. If someone at KONAMI or KABUSHIKI KAISHA SHUEISHA disagrees, please talk to me.
* If you want to contribute to this repository, your contribution must be either your own original code, or open source code with a
  clear acknowledgement of its origin. No code that was acquired through reverse engineering executable binaries will be accepted.
* No assets from the original games are included in this repo.

## License
The source code provided in this repository for OpenJoey is licenced under the [GNU General Public License version 3](https://www.gnu.org/licenses/gpl.html).

The original yaneSDK was released as public domain by Motohiro Isozaki aka [yaneurao](https://github.com/yaneurao).
You can also download the original source code on his website if you want.
[Official YaneSDK Homepage](https://bm98.yaneu.com/yaneSDK.html)

## TODO
* CI compile (something like a Docker image with msvc toolkit & wine)
```

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

