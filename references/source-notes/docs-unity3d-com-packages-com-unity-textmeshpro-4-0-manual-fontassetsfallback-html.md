# Fallback font assets | TextMeshPro | 4.0.0-pre.2

## 资料卡片

- 原始网址：https://docs.unity3d.com/Packages/com.unity.textmeshpro@4.0/manual/FontAssetsFallback.html
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:19.442840+00:00
- 内容校验：97c9c10922cc242d34f638963beb0ec867dfc620cc2739b6f1d274748cfbdc71

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/engine-routes/supplemental/unity.md](../engine-routes/supplemental/unity.md)

## 提取内容

Fallback font assets
Important
This package is deprecated. From Unity 2023.2, TextMesh Pro is part of the Unity UI (uGUI) package. For current documentation, refer to TextMesh Pro in the Unity UI package.
A font atlas, and by extension a font Asset, can only contain a certain number of glyphs. The exact number depends on the font, the size of the atlas texture, and the settings you use when generating the atlas. The fallback font system allows you to specify other font assets to search when TextMesh Pro can't find a glyph in a text object's font Asset.
This is useful in a variety of situations, including:
Working with languages that have very large alphabets (Chinese, Korean, and Japanese, for example). Use fallback fonts to distribute an alphabet across several assets.
Designing for mobile devices, where an imposed maximum texture size prevents you from fitting an entire set of glyphs in a single atlas of sufficient quality.
Including special characters from other alphabets in your text.
Local and general fallback font assets
Every font Asset can have its own list of fallback font assets. You set these in the font Asset properties.
You can also set general fallback font assets that apply to every TextMesh Pro font Asset in your project. You set these in the TextMesh Pro settings.
The fallback chain
In addition to a text object's fallback fonts, TextMesh Pro searches several other assets for missing glyphs. Together, these assets form the fallback chain.
The table below lists the assets in the fallback chain in the order in which they are searched.
Position:
Asset:
Defined in:
Notes:
1
TextMesh Pro object's primary Font Asset
Text object properties
2
Primary font assets Fallback Font Assets
Font Asset properties
TexMesh Pro searches these assets in the order they're listed in the font Asset properties.
The search is recursive, and includes each fallback Asset's fallback assets.
3
Text object's Sprite Asset
Text object properties
When searching sprite assets, TextMesh Pro looks for sprites with an assigned unicode value that matches the missing character's unicode value.
4
General Fallback Font Assets
TextMesh Pro settings
TexMesh Pro searches these assets in the order they're listed in the font Asset properties.
The search is recursive, and includes each fallback Asset's fallback assets.
5
Default Sprite Asset
TextMesh Pro settings
When searching sprite assets, TextMesh Pro looks for sprites with an assigned unicode value that matches the missing character's unicode value.
6
Default Font Asset
TextMesh Pro settings
7
Missing glyphs character
TextMesh Pro settings
The fallback chain search is designed to detect circular references so each Asset in the chain is only searched once.

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

