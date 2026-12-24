# IDWriteFactory::CreateTextLayout (dwrite.h) - Win32 apps | Microsoft Learn

## 资料卡片

- 原始网址：https://learn.microsoft.com/en-us/windows/win32/api/dwrite/nf-dwrite-idwritefactory-createtextlayout
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:30.568377+00:00
- 内容校验：d0306d7f8ae72d276c36bce57e78ef289c5123f92d2f368602a81f03a4f17322

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/runtime-win32-api.md](../runtime-win32-api.md)
- [references/sources.md](../sources.md)

## 提取内容

Documentation index: https://learn.microsoft.com/llms.txt
Read in English
Edit
Note
Access to this page requires authorization. You can try signing in or changing directories.
Access to this page requires authorization. You can try changing directories.
IDWriteFactory::CreateTextLayout method (dwrite.h)
Takes a string, text format, and associated constraints,
and produces an object that represents the fully analyzed
and formatted result.
Syntax
HRESULT CreateTextLayout(
[in] WCHAR const *string,
UINT32 stringLength,
IDWriteTextFormat *textFormat,
FLOAT maxWidth,
FLOAT maxHeight,
[out] IDWriteTextLayout **textLayout
);
Parameters
[in] string
Type: const WCHAR*
An array of characters that contains the string to create a new IDWriteTextLayout object from. This array must be of length stringLength and can contain embedded NULL characters.
stringLength
Type: UINT32
The number of characters in the string.
textFormat
Type: IDWriteTextFormat*
A pointer to an object that indicates the format to apply to the string.
maxWidth
Type: FLOAT
The width of the layout box.
maxHeight
Type: FLOAT
The height of the layout box.
[out] textLayout
Type: IDWriteTextLayout**
When this method returns, contains an address of a pointer to the resultant text layout object.
Return value
Type: HRESULT
If this method succeeds, it returns S_OK. Otherwise, it returns an HRESULT error code.
Requirements
Requirement
Value
Minimum supported client
Windows 7, Windows Vista with SP2 and Platform Update for Windows Vista [desktop apps | UWP apps]
Minimum supported server
Windows Server 2008 R2, Windows Server 2008 with SP2 and Platform Update for Windows Server 2008 [desktop apps | UWP apps]
Target Platform
Windows
Header
dwrite.h
Library
Dwrite.lib
DLL
Dwrite.dll
See also
IDWriteFactory
Feedback
Was this page helpful?
No
Need help with this topic?
Want to try using Ask Learn to clarify or guide you through this topic?
Additional resources
Last updated on
2024-02-22

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

