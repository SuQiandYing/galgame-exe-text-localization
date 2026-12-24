# CharNextA function (winuser.h) - Win32 apps | Microsoft Learn

## 资料卡片

- 原始网址：https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-charnexta
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:29.952691+00:00
- 内容校验：2335cae475096a2a3e7ded95571880c3da1b7127dfab08f0d6fac7ac50fe7591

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
CharNextA function (winuser.h)
Retrieves a pointer to the next character in a string. This function can handle strings consisting of either single- or multi-byte characters.
Syntax
LPSTR CharNextA(
[in] LPCSTR lpsz
);
Parameters
[in] lpsz
Type: LPCTSTR
A character in a null-terminated string.
Return value
Type: LPTSTR
The return value is a pointer to the next character in the string, or to the terminating null character if at the end of the string.
If
lpsz points to the terminating null character, the return value is equal to
lpsz.
Remarks
When called as an ANSI function, CharNext uses the system default code-page, whereas CharNextExA specifies a code-page to use.
This function works with default "user" expectations of characters when dealing with diacritics. For example:
A string that contains U+0061 U+030a "LATIN SMALL LETTER A" + COMBINING RING ABOVE" — which looks like "å", will advance two code points, not one.
A string that contains U+0061 U+0301 U+0302 U+0303 U+0304 — which looks like "a´^~¯", will advance five code points, not one,
and so on.
Note
The winuser.h header defines CharNext as an alias that automatically selects the ANSI or Unicode version of this function based on the definition of the UNICODE preprocessor constant. Mixing usage of the encoding-neutral alias with code that is not encoding-neutral can lead to mismatches that result in compilation or runtime errors. For more information, see Conventions for Function Prototypes.
Requirements
Requirement
Value
Minimum supported client
Windows 2000 Professional [desktop apps only]
Minimum supported server
Windows 2000 Server [desktop apps only]
Target Platform
Windows
Header
winuser.h (include Windows.h)
Library
User32.lib
DLL
User32.dll
See also
CharNextExA
CharPrev
Conceptual
Reference
Strings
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

