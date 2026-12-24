# GitHub - nunuhara/xsystem4 at d3aa29d01e740d00c160dfb9a14b445cd6a8167c · GitHub

## 资料卡片

- 原始网址：https://github.com/nunuhara/xsystem4/tree/d3aa29d01e740d00c160dfb9a14b445cd6a8167c
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:17.196883+00:00
- 内容校验：5c6b49edad1c2403d7255552dc166153eda6f2b1d5bc69729b122739cd0152c7

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/sources.md](../sources.md)

## 提取内容

Latest commit
History
1,760 Commits
.github/workflows
extra
fonts
include
notes
shaders
src
subprojects
test
.gitignore
.gitmodules
CMakeLists.txt
COPYING
README.md
debugger.scm
flake.lock
flake.nix
game_compatibility.md
meson.build
meson_options.txt
technology.haniwa.xsystem4.metainfo.xml
technology.haniwa.xsystem4.yml
xsystem4
xsystem4 is an implementation of AliceSoft's System 4 game engine for unix-like
operating systems.
Compatiblity
See the game compatibility table for a list of games
that can be played on xsystem4.
Building
First install the dependencies (corresponding Debian package in parentheses):
chibi-scheme [optional, for debugger]
bison (bison)
cglm (libcglm-dev) [optional, fetched by meson if not available]
flex (flex)
freetype (libfreetype-dev)
glew (libglew-dev)
meson (meson)
libffi (libffi-dev)
libpng (libpng-dev)
libsndfile (libsndfile-dev)
libturbojpeg (libturbojpeg0-dev)
libwebp (libwebp-dev)
SDL2 (libsdl2-dev)
zlib (zlib1g-dev)
Then fetch the git submodules,
git submodule init
git submodule update
(Alternatively, pass --recurse-submodules when cloning this repository)
Then build the xsystem4 executable with meson,
mkdir build
meson build
ninja -C build
Finally install it to your system (optional),
ninja -C build install
Windows
xsystem4 can be built on Windows using MSYS2.
First install MSYS2, and then open the MINGW64 shell and run the following command,
pacman -S make flex bison \
mingw-w64-x86_64-gcc \
mingw-w64-x86_64-meson \
mingw-w64-x86_64-pkg-config \
mingw-w64-x86_64-SDL2 \
mingw-w64-x86_64-freetype \
mingw-w64-x86_64-libjpeg-turbo \
mingw-w64-x86_64-libwebp \
mingw-w64-x86_64-libsndfile \
mingw-w64-x86_64-glew \
mingw-w64-x86_64-nasm \
mingw-w64-x86_64-diffutils
To build with FFmpeg support, you must compile FFmpeg as a static library:
git clone https://github.com/FFmpeg/FFmpeg.git
cd FFmpeg
git checkout n7.1.2
./configure --disable-everything \
--enable-decoder=mpegvideo \
--enable-decoder=mpeg1video \
--enable-decoder=mpeg2video \
--enable-decoder=mp2 \
--enable-parser=mpegaudio \
--enable-parser=mpegvideo \
--enable-demuxer=mpegps \
--enable-demuxer=mpegts \
--enable-demuxer=mpegtsraw \
--enable-demuxer=mpegvideo \
--enable-decoder=vc1 \
--enable-decoder=wmapro \
--enable-parser=vc1 \
--enable-hwaccel=vc1_d3d11va \
--enable-hwaccel=vc1_d3d11va2 \
--enable-hwaccel=vc1_dxva2 \
--enable-demuxer=asf \
--enable-protocol=file \
--enable-filter=scale \
--enable-static \
--disable-shared \
--extra-libs=-static \
--extra-cflags=--static
make
make install
cd ..
export PKG_CONFIG_PATH="/usr/local/lib/pkgconfig:$PKG_CONFIG_PATH"
Then build the xsystem4 executable with meson,
mkdir build
meson build
ninja -C build
To create a portable executable, it is neccessary to copy some DLLs into the same directory as xsystem4.exe.
You can determine the required DLLs with the following command,
ldd build/src/xsystem4.exe | grep mingw64
The fonts and shaders directories must also be shipped together with xsystem4.exe.
Installing
If building from source, run:
ninja -C build install
to install xsystem4 on your system.
Windows
The recommended way to install on Windows is to copy the xsystem4 directory
into the game directory. E.g. if Sengoku Rance is installed at
C:\Games\AliceSoft\Sengoku Rance, then your filesystem should look something
like this:
C:\
Games\
AliceSoft\
Sengoku Rance\
System40.ini
xsystem4\
xsystem4.exe
...
Running
You can run a game by passing the path to its game directory to the xsystem4
executable,
build/src/xsystem4 /path/to/game_directory
Alternatively, run xsystem4 from within the game directory,
cd /path/to/game_directory
xsystem4
Windows
If you've installed xsystem4 into the game directory as described above, simply
double-click xsystem4.exe to run the game.
About
Cross-platform implementation of AliceSoft's System 4 engine
Resources
Readme
License
Activity
Stars
115 stars
Watchers
7 watching
Forks
27 forks
Report repository
Releases
Packages
Used by
Contributors
Languages

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

