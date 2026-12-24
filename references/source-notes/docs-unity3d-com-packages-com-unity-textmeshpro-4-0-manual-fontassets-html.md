# Font Assets | TextMeshPro | 4.0.0-pre.2

## 资料卡片

- 原始网址：https://docs.unity3d.com/Packages/com.unity.textmeshpro@4.0/manual/FontAssets.html
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:18.935881+00:00
- 内容校验：366bc043fce7c9840503461996858020cb2771f1fb716c0545a37680c0e6b373

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/engine-routes/supplemental/unity.md](../engine-routes/supplemental/unity.md)

## 提取内容

Font Assets
Important
This package is deprecated. From Unity 2023.2, TextMesh Pro is part of the Unity UI (uGUI) package. For current documentation, refer to TextMesh Pro in the Unity UI package.
To use different fonts with TextMesh Pro, you need to create font assets. TextMesh Pro has its own font Asset format that is distinct from, but related to, Unity's regular font Asset format. You create TextMesh Pro font assets from Unity font assets.
Every TextMesh Pro font Asset has two sub-Assets:
Font atlas: a black and white or grayscale texture file that contains all of the characters included in the font Asset.
Example of a font atlas
Font material: a material that controls the appearance of TextMesh Pro text using one of the TextMesh Pro shaders.
Font assets must be in a specific folder so TextMesh Pro can find them and include them in builds. To change the default folder for font assets, got to the TextMesh Pro settings and set the Default Font Asset > Path option.
Creating Font Assets
To create a TextMesh Pro font Asset, use the TexMesh Pro Font Asset Creator.
You can also create an empty TextMesh Pro font Asset from the Unity main menu. An empty font asset does not contain any characters by default, you must add them later. To create an empty TextMesh Pro font asset, select a Unity font Asset and then select Asset > Create > TextMeshPro > Font Asset from the menu.
Types of font atlas
Font Assets can have the following types of font atlas:
Distance Field: This type of atlas contains signed distance field (SDF) information.
This is the recommended Font Asset type for most applications because SDF atlases produce text that is smooth when transformed.
Smooth/Hinted Smooth: This type of atlas is an antialiased bitmap texture. A Hinted smooth atlas aligns glyph pixels with texture pixels to produce a smoother result.
Smooth atlases work well for static text that is viewed head on, in situations where there is a good correspondence between texture pixels and screen pixels. Transforming text generated from a smooth atlas blurs the text edges.
Raster/Raster Hinted: Raster atlases are un-smoothed bitmap textures. They almost always produce text with jagged, pixellated edges. The Hinted rater atlases align glyph pixels with texture pixels to produce a smoother result.
Get Font Features
This option determines if OpenType font features should be retrieved from the source font file as new characters and glyphs are added to the font asset. Disabling this option will prevent extracting font features.
To update the Get Font Features option on a FontAsset:
Select the FontAsset
In the FontAsset inspector, navigate to the Generation Settings section.
Select Get Font Features.
Reset
The Reset context menu option clears all tables which includes the Character and Glyph tables along with all font features tables such as the Ligature, Glyph Adjustment, Mark to Base, Mark to Mark tables. This option also clears the font asset's atlas texture and resets it back to size zero.
To reset a FontAsset:
Select the FontAsset
Expand the top right menu in the FontAsset Inspector.
Select Reset.
Clear Dynamic Data
The Clear Dynamic Data context menu option clears the character and glyph tables as well as the font asset's atlas texture which is also resized back to size zero. This option preserves all font feature table data such as Ligatures, Glyph Adjustment, Mark to Base, Mark to Mark, etc.
To clear a FontAsset:
Select the FontAsset
Expand the top right menu in the FontAsset Inspector.
Select Clear Dynamic Data.
This preserves the custom ligatures, kernings, and diacritical marks you added to the font asset when clearing the atlas.
Clear Dynamic Data on Build
The "Clear Dynamic Data on Build" performs the same function as the "Clear Dynamic Data" context menu option but performs this operation when creating a build as well as when closing the Editor.
To update the Clear Dynamic Data on Build option:
Select the FontAsset
In the FontAsset inspector, navigate to the Generation Settings section.
Select Clear Dynamic Data on Build.

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

