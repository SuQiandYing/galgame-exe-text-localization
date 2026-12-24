# GitHub - ATSPwang618/artemis-engine-port-tools: 这个是一个关于artemis engine引擎跨平台移植的工具合集包，Artemis engine是一款非常流行的跨平台gal引擎，目前已支持switch、PSVita、PS4、PS5、IOS、ANDROID主流平台 · GitHub

## 资料卡片

- 原始网址：https://github.com/ATSPwang618/artemis-engine-port-tools
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:45.452264+00:00
- 内容校验：2693d613d977a1388bb4f3fea602bb29738ce0d5f0196d5b83b0ac68f938b86c

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/sources.md](../sources.md)

## 提取内容

Latest commit
History
35 Commits
Artemis engine开发文档说明
Artemis引擎必备工具
PFS文件解包工具
key社SiglusEngine引擎研究一键转换Artemis脚本
ArtemisEngineAndroid-ver2.7.6.2.7z
LICENSE
PlayStation_Vita_illustration.svg.png
README.md
artemis Android（支持emote工程）.zip
asb解密查看方法说明.zip
ios模板包.ipa
artemis-engine-port-tools
这个是一个关于artemis engine引擎跨平台移植的工具合集包
特别感谢@listen大大的在psvita上ogv硬件解析的解决方案：https://github.com/SpriteLisen/VitaArtemisOGVShim/tree/master
说明：
（1）artemis Android
1.将artemis项目打包成安卓apk的工程文件
2.用法：
（1）pc上安装好java和Android studio，按照默认位置进行配置android sdk的环境变量（配置环境遇到问题建议问问deepseek，每个人的电脑都不一样）
（2）ArtemisEngineAndroid目录下新建一个文件local.properties，内容是：
---------------------------------
# 使用双反斜杠转义
sdk.dir=C\:\\Users\\26241\\AppData\\Local\\Android\\Sdk
# 或使用正斜杠（推荐）
sdk.dir=C:/Users/26241/AppData/Local/Android/Sdk
----------------------------------
（3）将Artemis项目文件的所有游戏资源移动到ArtemisEngineAndroid\app\src\main\assets目录下方
注意启动ini文件要加入安卓端启动配置信息
（4）cmd打开ArtemisEngineAndroid目录，运行命令
cmd打开ArtemisEngineAndroid目录，运行命令
构建调试版本（用于开发测试）：
.\gradlew.bat clean assembleDebug --offline --stacktrace
构建发行版本（带签名，用于正式发布）：
.\gradlew.bat clean assembleRelease --offline --stacktrace
（5）.在build目录下找到输出的apk文件：
- 调试版本：app\build\outputs\apk\debug\app-debug.apk
- 发行版本：app\build\outputs\apk\release\app-release.apk
（2）asb解密查看：
用法：
cmd打开软件，输入命令asbutil.exe的路径 asb文件路径
例如：C:\Users\26241\Desktop\asbutil.exe C:\Users\26241\Desktop\script.asb
即可得到这个asb文件里面的明文代码：
C:\Users\26241>C:\Users\26241\Desktop\asbutil.exe C:\Users\26241\Desktop\script.asb
（3）ios模板包.ipa
这个是ios的官方逆向模版壳，需要mac电脑进行打包文件，我没有这个，只能拜托大家自行尝试啦！
（4）artemis Android（支持emote工程）
这个是支持emote的模版官方逆向壳，与artemis Android一样的用法，目前我没尝试
（5）PFS文件解包工具
这个是对Artemis engine的独有数据包xxx.pfs的解包工具集合
使用方法详细参见目录集合
（6）批量处理Artemis engine 工程分辨率
推荐使用工具VisualNovelUpscaler
地址：https://github.com/hokejyo/VisualNovelUpscaler
（7）下载文件说明：
备份：Artemis engine的SDK
KZJJ00001:psvita 平台的模板游戏
注意：pc平台要开启播放mp4的功能需要安装文件里面的补丁包！！切记！！
在此特别感谢群友@沧海的分享，感谢@Anno tokyo大佬的无私分享！！
特别感谢项目：https://github.com/morkt/GARbro
About
这个是一个关于artemis engine引擎跨平台移植的工具合集包，Artemis engine是一款非常流行的跨平台gal引擎，目前已支持switch、PSVita、PS4、PS5、IOS、ANDROID主流平台
www.ies-net.com/?page_id=2
Resources
Readme
GPL-3.0 license
Activity
Stars
65 stars
Watchers
1 watching
Forks
6 forks
Report repository
Releases
Packages
Contributors
Languages

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

