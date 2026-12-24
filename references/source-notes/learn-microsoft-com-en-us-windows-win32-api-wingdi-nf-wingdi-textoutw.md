# TextOutW function (wingdi.h) - Win32 apps | Microsoft Learn

## 资料卡片

- 原始网址：https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-textoutw
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:28.595345+00:00
- 内容校验：6117a40976f4e1d26ae5c2b2382a3dec4e2b26fbdb59873484bccbb37639a6e5

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/runtime-branch-tracing.md](../runtime-branch-tracing.md)
- [references/runtime-win32-api.md](../runtime-win32-api.md)
- [references/sources.md](../sources.md)

## 提取内容

Documentation index: https://learn.microsoft.com/llms.txt
Read in English
Edit
Note
Access to this page requires authorization. You can try signing in or changing directories.
Access to this page requires authorization. You can try changing directories.
TextOutW function (wingdi.h)
The TextOut function writes a character string at the specified location, using the currently selected font, background color, and text color.
Syntax
BOOL TextOutW(
[in] HDC hdc,
[in] int x,
[in] int y,
[in] LPCWSTR lpString,
[in] int c
);
Parameters
[in] hdc
A handle to the device context.
[in] x
The x-coordinate, in logical coordinates, of the reference point that the system uses to align the string.
[in] y
The y-coordinate, in logical coordinates, of the reference point that the system uses to align the string.
[in] lpString
A pointer to the string to be drawn. The string does not need to be zero-terminated, because cchString specifies the length of the string.
[in] c
The length of the string pointed to by lpString, in characters.
Return value
If the function succeeds, the return value is nonzero.
If the function fails, the return value is zero.
Remarks
The interpretation of the reference point depends on the current text-alignment mode. An application can retrieve this mode by calling the GetTextAlign function; an application can alter this mode by calling the SetTextAlign function. You can use the following values for text alignment. Only one flag can be chosen from those that affect horizontal and vertical alignment. In addition, only one of the two flags that alter the current position can be chosen.
Term
Description
TA_BASELINE
The reference point will be on the base line of the text.
TA_BOTTOM
The reference point will be on the bottom edge of the bounding rectangle.
TA_TOP
The reference point will be on the top edge of the bounding rectangle.
TA_CENTER
The reference point will be aligned horizontally with the center of the bounding rectangle.
TA_LEFT
The reference point will be on the left edge of the bounding rectangle.
TA_RIGHT
The reference point will be on the right edge of the bounding rectangle.
TA_NOUPDATECP
The current position is not updated after each text output call. The reference point is passed to the text output function.
TA_RTLREADING
Middle East language edition of Windows: The text is laid out in right to left reading order, as opposed to the default left to right order. This applies only when the font selected into the device context is either Hebrew or Arabic.
TA_UPDATECP
The current position is updated after each text output call. The current position is used as the reference point.
By default, the current position is not used or updated by this function. However, an application can call the SetTextAlign function with the fMode parameter set to TA_UPDATECP to permit the system to use and update the current position each time the application calls TextOut for a specified device context. When this flag is set, the system ignores the nXStart and nYStart parameters on subsequent TextOut calls.
When the TextOut function is placed inside a path bracket, the system generates a path for the TrueType text that includes each character plus its character box. The region generated is the character box minus the text, rather than the text itself. You can obtain the region enclosed by the outline of the TrueType text by setting the background mode to transparent before placing the TextOut function in the path bracket. Following is sample code that demonstrates this procedure.
// Obtain the window's client rectangle
GetClientRect(hwnd, &r);
// THE FIX: by setting the background mode
// to transparent, the region is the text itself
// SetBkMode(hdc, TRANSPARENT);
// Bracket begin a path
BeginPath(hdc);
// Send some text out into the world
TCHAR text[ ] = "Defenestration can be hazardous";
TextOut(hdc,r.left,r.top,text, ARRAYSIZE(text));
// Bracket end a path
EndPath(hdc);
// Derive a region from that path
SelectClipPath(hdc, RGN_AND);
// This generates the same result as SelectClipPath()
// SelectClipRgn(hdc, PathToRegion(hdc));
// Fill the region with grayness
FillRect(hdc, &r, GetStockObject(GRAY_BRUSH));
Examples
For an example, see Enumerating the Installed Fonts.
Note
The wingdi.h header defines TextOut as an alias that automatically selects the ANSI or Unicode version of this function based on the definition of the UNICODE preprocessor constant. Mixing usage of the encoding-neutral alias with code that is not encoding-neutral can lead to mismatches that result in compilation or runtime errors. For more information, see Conventions for Function Prototypes.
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
wingdi.h (include Windows.h)
Library
Gdi32.lib
DLL
Gdi32.dll
See also
Font and Text Functions
Fonts and Text Overview
GetTextAlign
SelectObject
SetBkColor
SetTextAlign
SetTextColor
TabbedTextOut
Feedback
Was this page helpful?
No
Need help with this topic?
Want to try using Ask Learn to clarify or guide you through this topic?
Additional resources
Last updated on
2023-02-09

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

