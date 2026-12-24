# Electron、NW.js 与 WebView

## 先识别实际运行时

固定主 EXE、Electron 或 NW.js 版本、架构、启动参数和被加载的资源目录。检查 app.asar、resources、www、preload、renderer、locale、字体和 native addon。桌面 EXE 可能只是 Chromium 启动器，页面字符串通常在 JavaScript、HTML、JSON、数据库或远端资源中。

## 从画面追到字符串

对同一段可见文字检查 DOM textContent、Canvas fillText、CSS font-family、WebFont、WebAssembly canvas 和图片文字。沿页面脚本追踪 preload、IPC、Node Buffer、TextDecoder/Encoder 和 native addon。JavaScript 字符串与 Node 字节缓冲是不同的数据对象，明确标出 UTF-8、UTF-16LE 或其它字节边界。

文字在 Chromium 中已正确而本机窗口标题、文件名或 native addon 输出乱码时，单独调查对应原生接口和缓冲区。网页字符正确也不能证明 Canvas 字体、WebFont fallback 或图片内文字正常。

## 选择修改位置

项目层优先使用翻译表、JSON/SQLite API 和 renderer 资源。JSON 需要按数据结构读写并保留转义、数值和事件命令。重打包 ASAR 时检查 Electron 版本、资源完整性、签名和启动加载路径。只有原生 addon、launcher 或系统 API 调用实际接收窄字节时，才进入 EXE/DLL 编码补丁流程。

## 运行时回归

验证页面对白、选项、历史、存档标签、设置、系统提示、字体加载、长行换行、emoji 和自定义插件。记录每个页面或 native path 的文本来源、字体、测宽和绘制方式。

## 来源

- [Electron ASAR Archives](https://www.electronjs.org/docs/latest/tutorial/asar-archives)
- [Electron webContents API](https://www.electronjs.org/docs/latest/api/web-contents)

